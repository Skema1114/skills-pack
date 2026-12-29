"""Automated static repository & security hygiene scanner (Python stdlib only)."""

from __future__ import annotations

import os
import re
import subprocess
from pathlib import Path
from typing import Any

IGNORED_DIRS = {
    ".git",
    "node_modules",
    ".next",
    ".nuxt",
    ".svelte-kit",
    "dist",
    "build",
    "out",
    "coverage",
    "venv",
    ".venv",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".turbo",
}

TEXT_EXTENSIONS = {
    ".py",
    ".js",
    ".jsx",
    ".ts",
    ".tsx",
    ".mjs",
    ".cjs",
    ".json",
    ".yaml",
    ".yml",
    ".toml",
    ".env",
    ".ini",
    ".cfg",
    ".conf",
    ".html",
    ".vue",
    ".svelte",
    ".php",
    ".rb",
    ".go",
    ".java",
    ".sql",
    ".sh",
    ".md",
}

MAX_FILE_BYTES = 512 * 1024

SECRET_REGEXES: list[tuple[str, re.Pattern[str]]] = [
    ("OpenAI/API key", re.compile(r"\bsk-(?:proj-|live-)?[A-Za-z0-9_-]{20,}\b")),
    ("Stripe secret/live key", re.compile(r"\b(?:sk|rk)_(?:live|test)_[A-Za-z0-9]{16,}\b")),
    ("AWS Access Key ID", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub Token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}\b")),
    ("Google API Key", re.compile(r"\bAIza[0-9A-Za-z\-_]{35}\b")),
    ("Private Key Block", re.compile(r"-----BEGIN (?:RSA |EC |DSA |OPENSSH )?PRIVATE KEY-----")),
]

HARDCODED_PASSWORD_RE = re.compile(
    r"""(?i)\b(?:password|passwd|db_password|api_secret|jwt_secret|secret_key)\b\s*[:=]\s*['"]([^'"]{6,})['"]"""
)
PLACEHOLDER_HINTS = ("example", "placeholder", "changeme", "your_", "xxx", "test", "dummy", "process.env", "os.environ")

SQLI_PATTERNS = [
    re.compile(r"""(?i)(?:SELECT|INSERT\s+INTO|UPDATE|DELETE\s+FROM)\b[^;\n]*(?:\+\s*[a-zA-Z_]|f['"]|\$\{)"""),
]
XSS_PATTERNS = [
    re.compile(r"\bdangerouslySetInnerHTML\b"),
    re.compile(r"\.innerHTML\s*="),
    re.compile(r"\beval\s*\("),
]
INSECURE_TLS_PATTERNS = [
    re.compile(r"rejectUnauthorized\s*:\s*false"),
    re.compile(r"verify\s*=\s*False"),
]
WEAK_HASH_PATTERNS = [
    re.compile(r"(?i)\b(?:md5|sha1)\s*\(.*password"),
]
CORS_WILDCARD_PATTERNS = [
    re.compile(r"""(?i)Access-Control-Allow-Origin['"]?\s*[:=,]\s*['"]\*['"]"""),
    re.compile(r"""(?i)cors\s*\(\s*\)"""),
    re.compile(r"""(?i)origin\s*:\s*['"]\*['"]"""),
]
INSECURE_COOKIE_PATTERNS = [
    re.compile(r"""(?i)httpOnly\s*:\s*false"""),
    re.compile(r"""(?i)secure\s*:\s*false"""),
]
VERBOSE_ERROR_PATTERNS = [
    re.compile(r"""(?i)(?:res|response)\.(?:status\([^)]+\)\.)?(?:json|send)\([^)]*(?:err|error)\.stack"""),
    re.compile(r"""traceback\.format_exc\(\)"""),
]
DEBUG_MODE_PATTERNS = [
    re.compile(r"""(?i)^\s*DEBUG\s*=\s*(?:true|1)\b""", re.M),
    re.compile(r"""app\.run\([^)]*debug\s*=\s*True"""),
]
SENSITIVE_LOG_PATTERNS = [
    re.compile(r"""(?i)(?:console\.log|logger\.(?:info|debug|warn|error)|print)\([^)]*(?:password|token|secret|authorization|api_key)"""),
]
CLIENT_PRICE_HINT_PATTERNS = [
    re.compile(r"""(?i)(?:req\.body|request\.json)\s*(?:\.|\[\s*['"])(?:price|total|amount|unit_price)\b"""),
]


def _iter_project_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in sorted(dirnames) if d not in IGNORED_DIRS]
        for fname in sorted(filenames):
            fpath = Path(dirpath) / fname
            files.append(fpath)
    return files


def _read_text_safe(fpath: Path) -> str | None:
    try:
        if fpath.stat().st_size > MAX_FILE_BYTES:
            return None
        return fpath.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None


def _find_line_matches(text: str, patterns: list[re.Pattern[str]], rel_path: str, limit: int = 5) -> list[dict[str, Any]]:
    hits: list[dict[str, Any]] = []
    for idx, line in enumerate(text.splitlines(), start=1):
        for pat in patterns:
            if pat.search(line):
                hits.append({"file": rel_path, "line": idx, "snippet": line.strip()[:140]})
                if len(hits) >= limit:
                    return hits
                break
    return hits


def _check_git_history(root: Path) -> dict[str, Any]:
    if not (root / ".git").exists():
        return {"available": False, "exposed_files_in_history": []}
    try:
        proc = subprocess.run(
            ["git", "log", "--all", "--pretty=format:", "--name-only"],
            cwd=str(root),
            capture_output=True,
            text=True,
            timeout=8,
            check=False,
        )
        if proc.returncode != 0:
            return {"available": False, "exposed_files_in_history": []}
        risky_names = []
        seen = set()
        for raw in proc.stdout.splitlines():
            name = raw.strip()
            if not name or name in seen:
                continue
            seen.add(name)
            base = os.path.basename(name)
            if (
                base == ".env"
                or (base.startswith(".env.") and not base.endswith((".example", ".sample", ".template")))
                or base.endswith((".pem", ".key", ".p12", ".pfx"))
            ):
                risky_names.append(name)
        return {"available": True, "exposed_files_in_history": risky_names[:20]}
    except (OSError, subprocess.TimeoutExpired):
        return {"available": False, "exposed_files_in_history": []}


def scan_project(project_path: str, check_git_history: bool = True) -> dict[str, Any]:
    """Run static security, privacy-doc, and config checks against a project directory."""
    root = Path(project_path).expanduser().resolve()
    if not root.exists() or not root.is_dir():
        raise FileNotFoundError(f"Diretório não encontrado: {project_path}")

    files = _iter_project_files(root)
    findings: dict[str, list[dict[str, Any]]] = {
        "exposed_env_files": [],
        "hardcoded_secrets": [],
        "sqli_patterns": [],
        "xss_patterns": [],
        "insecure_tls": [],
        "weak_hash": [],
        "cors_wildcard": [],
        "insecure_cookie_flags": [],
        "verbose_errors": [],
        "debug_mode": [],
        "sensitive_logging": [],
        "client_price_hint": [],
    }
    signals: dict[str, Any] = {
        "lockfiles": [],
        "manifests": [],
        "gitignore_covers_env": False,
        "has_rate_limit_hint": False,
        "has_security_headers_hint": False,
        "has_webhook_verification_hint": False,
        "legal_docs": {
            "privacy": [],
            "terms": [],
            "cookies": [],
            "refund": [],
            "ai_transparency": [],
        },
    }

    for fpath in files:
        rel = str(fpath.relative_to(root))
        low_rel = rel.lower()
        base = fpath.name

        if base in {"package-lock.json", "pnpm-lock.yaml", "yarn.lock", "poetry.lock", "uv.lock", "Pipfile.lock"}:
            signals["lockfiles"].append(rel)
        if base in {"package.json", "requirements.txt", "pyproject.toml"}:
            signals["manifests"].append(rel)

        if base == ".env" or (base.startswith(".env.") and not base.endswith((".example", ".sample", ".template"))):
            findings["exposed_env_files"].append({"file": rel, "reason": "Arquivo .env presente no workspace"})
        if base.endswith((".pem", ".key", ".p12", ".pfx")) and "public" not in low_rel:
            findings["exposed_env_files"].append({"file": rel, "reason": "Possível chave privada no workspace"})

        if any(tok in low_rel for tok in ("privac", "lgpd")):
            signals["legal_docs"]["privacy"].append(rel)
        if any(tok in low_rel for tok in ("terms", "termos")):
            signals["legal_docs"]["terms"].append(rel)
        if "cookie" in low_rel:
            signals["legal_docs"]["cookies"].append(rel)
        if any(tok in low_rel for tok in ("refund", "reembolso")):
            signals["legal_docs"]["refund"].append(rel)

        if fpath.suffix.lower() not in TEXT_EXTENSIONS and base not in {".gitignore", ".env", "Dockerfile"}:
            continue

        text = _read_text_safe(fpath)
        if text is None:
            continue

        if base == ".gitignore" and ".env" in text:
            signals["gitignore_covers_env"] = True

        # Skip scanning markdown docs for code vulnerability patterns
        if fpath.suffix.lower() == ".md":
            if re.search(r"(?i)(intelig[eê]ncia artificial|artificial intelligence|\bIA\b|\bAI\b)", text):
                signals["legal_docs"]["ai_transparency"].append(rel)
            continue

        # Secret checks
        for label, pat in SECRET_REGEXES:
            for idx, line in enumerate(text.splitlines(), start=1):
                if pat.search(line):
                    findings["hardcoded_secrets"].append({"file": rel, "line": idx, "kind": label})
                    break
        for idx, line in enumerate(text.splitlines(), start=1):
            m = HARDCODED_PASSWORD_RE.search(line)
            if m:
                val = m.group(1).lower()
                if not any(h in val for h in PLACEHOLDER_HINTS):
                    findings["hardcoded_secrets"].append({"file": rel, "line": idx, "kind": "Hardcoded password/secret"})
                    break

        findings["sqli_patterns"].extend(_find_line_matches(text, SQLI_PATTERNS, rel, 3))
        findings["xss_patterns"].extend(_find_line_matches(text, XSS_PATTERNS, rel, 3))
        findings["insecure_tls"].extend(_find_line_matches(text, INSECURE_TLS_PATTERNS, rel, 3))
        findings["weak_hash"].extend(_find_line_matches(text, WEAK_HASH_PATTERNS, rel, 3))
        findings["cors_wildcard"].extend(_find_line_matches(text, CORS_WILDCARD_PATTERNS, rel, 3))
        findings["insecure_cookie_flags"].extend(_find_line_matches(text, INSECURE_COOKIE_PATTERNS, rel, 3))
        findings["verbose_errors"].extend(_find_line_matches(text, VERBOSE_ERROR_PATTERNS, rel, 3))
        findings["debug_mode"].extend(_find_line_matches(text, DEBUG_MODE_PATTERNS, rel, 3))
        findings["sensitive_logging"].extend(_find_line_matches(text, SENSITIVE_LOG_PATTERNS, rel, 3))
        findings["client_price_hint"].extend(_find_line_matches(text, CLIENT_PRICE_HINT_PATTERNS, rel, 3))

        low_text = text.lower()
        if any(k in low_text for k in ("ratelimit", "rate_limit", "slowapi", "express-rate-limit", "upstash/ratelimit")):
            signals["has_rate_limit_hint"] = True
        if any(k in low_text for k in ("helmet(", "content-security-policy", "strict-transport-security", "x-frame-options")):
            signals["has_security_headers_hint"] = True
        if any(k in low_text for k in ("constructevent(", "x-signature", "hmac", "webhook_secret")):
            signals["has_webhook_verification_hint"] = True

    git_history = _check_git_history(root) if check_git_history else {"available": False, "exposed_files_in_history": []}

    # Map automated findings to checklist requirement IDs
    auto_status: dict[int, dict[str, Any]] = {}

    def set_auto(req_id: int, status: str, detail: str) -> None:
        auto_status[req_id] = {"status": status, "detail": detail}

    set_auto(4, "failed" if findings["insecure_tls"] else "needs_review",
             f"{len(findings['insecure_tls'])} bypass(es) de TLS detectados" if findings["insecure_tls"] else "Nenhum bypass TLS no código; confirmar HTTPS em produção.")
    set_auto(5, "failed" if findings["weak_hash"] else "needs_review",
             "Uso de hash fraco (MD5/SHA1) detectado." if findings["weak_hash"] else "Confirmar uso de Argon2id/bcrypt/scrypt no cadastro.")
    set_auto(6, "failed" if findings["sqli_patterns"] else "passed",
             f"{len(findings['sqli_patterns'])} padrão(ões) suspeito(s) de concatenação SQL." if findings["sqli_patterns"] else "Nenhuma concatenação SQL óbvia detectada.")
    set_auto(7, "failed" if findings["xss_patterns"] else "needs_review",
             f"{len(findings['xss_patterns'])} uso(s) de innerHTML/dangerouslySetInnerHTML/eval." if findings["xss_patterns"] else "Sem sinks óbvios de XSS; confirmar tokens anti-CSRF.")
    set_auto(8, "passed" if signals["has_rate_limit_hint"] else "warning",
             "Referência a rate limiting encontrada." if signals["has_rate_limit_hint"] else "Nenhum middleware comum de rate limit detectado.")
    set_auto(10, "passed" if signals["lockfiles"] else ("warning" if signals["manifests"] else "needs_review"),
             f"Lockfiles encontrados: {', '.join(signals['lockfiles'])}" if signals["lockfiles"] else "Manifesto sem lockfile detectado.")
    set_auto(11, "passed" if signals["legal_docs"]["privacy"] else "warning",
             f"Arquivos encontrados: {signals['legal_docs']['privacy'][:3]}" if signals["legal_docs"]["privacy"] else "Nenhum arquivo/rota óbvia de Política de Privacidade encontrado.")
    set_auto(16, "passed" if signals["legal_docs"]["cookies"] else "warning",
             f"Arquivos encontrados: {signals['legal_docs']['cookies'][:3]}" if signals["legal_docs"]["cookies"] else "Nenhuma referência de Política de Cookies encontrada por nome de arquivo.")
    set_auto(21, "passed" if signals["legal_docs"]["terms"] else "warning",
             f"Arquivos encontrados: {signals['legal_docs']['terms'][:3]}" if signals["legal_docs"]["terms"] else "Nenhum arquivo/rota óbvia de Termos de Uso encontrado.")
    set_auto(25, "passed" if signals["legal_docs"]["refund"] else "needs_review",
             f"Arquivos encontrados: {signals['legal_docs']['refund'][:3]}" if signals["legal_docs"]["refund"] else "Confirmar política de reembolso visível no checkout.")
    set_auto(32, "warning" if findings["sensitive_logging"] else "needs_review",
             f"{len(findings['sensitive_logging'])} log(s) potencialmente com token/senha." if findings["sensitive_logging"] else "Confirmar redação de PII/segredos nos logs de produção.")
    set_auto(41, "failed" if (findings["exposed_env_files"] or findings["debug_mode"]) else "passed",
             "Arquivos .env/chaves ou modo DEBUG detectados." if (findings["exposed_env_files"] or findings["debug_mode"]) else "Sem .env exposto/DEBUG=True óbvio; validar .gitignore e ambiente de produção.")
    set_auto(42, "warning" if findings["client_price_hint"] else "needs_review",
             f"{len(findings['client_price_hint'])} leitura(s) de price/total/amount no request body — revisar se o cálculo é refeito no servidor." if findings["client_price_hint"] else "Confirmar recálculo server-side caso haja pagamentos.")
    set_auto(43, "failed" if findings["verbose_errors"] else "passed",
             f"{len(findings['verbose_errors'])} resposta(s) expondo stack/traceback." if findings["verbose_errors"] else "Nenhuma exposição óbvia de stack trace detectada.")
    set_auto(44, "passed" if signals["has_webhook_verification_hint"] else "needs_review",
             "Indício de verificação criptográfica/HMAC de webhook encontrado." if signals["has_webhook_verification_hint"] else "Se houver pagamento, confirmar assinatura de webhook.")
    set_auto(45, "failed" if findings["hardcoded_secrets"] else "passed",
             f"{len(findings['hardcoded_secrets'])} possível(is) segredo(s) hardcoded." if findings["hardcoded_secrets"] else "Nenhum padrão de chave/segredo hardcoded detectado.")
    set_auto(48, "failed" if findings["cors_wildcard"] else "needs_review",
             f"{len(findings['cors_wildcard'])} configuração(ões) de CORS aberto ('*')." if findings["cors_wildcard"] else "Sem CORS '*' óbvio; confirmar allowlist em produção.")
    set_auto(49, "passed" if signals["has_security_headers_hint"] else "warning",
             "Configuração de headers de segurança encontrada." if signals["has_security_headers_hint"] else "Headers de segurança (CSP/HSTS/Helmet) não detectados no código.")
    set_auto(50, "failed" if findings["insecure_cookie_flags"] else "needs_review",
             f"{len(findings['insecure_cookie_flags'])} flag(s) inseguras de cookie (httpOnly/secure: false)." if findings["insecure_cookie_flags"] else "Confirmar HttpOnly, Secure e SameSite nos cookies de sessão.")
    if git_history["available"]:
        set_auto(53, "failed" if git_history["exposed_files_in_history"] else "passed",
                 f"Arquivos sensíveis no histórico Git: {git_history['exposed_files_in_history']}" if git_history["exposed_files_in_history"] else "Histórico Git sem .env ou chaves privadas rastreadas.")
    else:
        set_auto(53, "needs_review", "Repositório Git não encontrado ou histórico indisponível.")

    return {
        "project_path": str(root),
        "files_scanned": len(files),
        "findings": findings,
        "signals": signals,
        "git_history": git_history,
        "auto_status": {str(k): v for k, v in sorted(auto_status.items())},
    }
