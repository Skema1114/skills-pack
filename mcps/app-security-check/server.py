#!/usr/bin/env python3
"""MCP server (stdio JSON-RPC 2.0, Python stdlib only) for 54-item app security & compliance verification."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

from scanner import scan_project

BASE_DIR = Path(__file__).resolve().parent
CHECKLIST_PATH = BASE_DIR / "checklist.json"

SERVER_INFO = {
    "name": "app-security-check",
    "version": "2.0.0",
}

SUPPORTED_PROTOCOL_VERSION = "2024-11-05"


def _load_checklist() -> dict[str, Any]:
    return json.loads(CHECKLIST_PATH.read_text(encoding="utf-8"))


TOOLS: list[dict[str, Any]] = [
    {
        "name": "list_requirements",
        "description": "Lista os 54 requisitos de segurança, LGPD, consumidor, IA, OWASP e pré-lançamento. Pode filtrar por categoria ou severidade.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "category": {
                    "type": "string",
                    "description": "Opcional: seguranca, privacidade_lgpd, consumidor_comercial, ia_operacao, owasp_vibe, pre_lancamento",
                },
                "severity": {
                    "type": "string",
                    "description": "Opcional: critical, high, medium",
                },
            },
        },
    },
    {
        "name": "get_requirement",
        "description": "Retorna os detalhes completos de um requisito pelo ID (1 a 54), incluindo o que verificar e evidência esperada.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "id": {"type": "integer", "minimum": 1, "maximum": 54},
            },
            "required": ["id"],
        },
    },
    {
        "name": "scan_project",
        "description": "Executa varredura estática automática em um diretório de projeto (segredos, .env, histórico Git, SQLi, XSS, CORS, cookies, erros verbosos, docs legais e lockfiles) mapeada para o checklist de 54 itens.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "project_path": {"type": "string", "description": "Caminho absoluto do projeto a analisar"},
                "check_git_history": {"type": "boolean", "default": True},
            },
            "required": ["project_path"],
        },
    },
    {
        "name": "verify_app",
        "description": "Consolida autoavaliação manual e/ou scan automático de um projeto em um relatório pontuado dos 54 requisitos, destacando falhas críticas primeiro.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "project_name": {"type": "string"},
                "scan_path": {"type": "string", "description": "Opcional: caminho do repositório para rodar scan automático antes de consolidar"},
                "assessments": {
                    "type": "array",
                    "description": "Lista opcional de avaliações manuais [{id, status: passed|failed|partial|not_verified, evidence}]",
                    "items": {
                        "type": "object",
                        "properties": {
                            "id": {"type": "integer"},
                            "status": {"type": "string", "enum": ["passed", "failed", "partial", "not_verified"]},
                            "evidence": {"type": "string"},
                        },
                        "required": ["id", "status"],
                    },
                },
            },
            "required": ["project_name"],
        },
    },
    {
        "name": "import_security_report",
        "description": "Importa um relatório autorizado de teste de segurança/pentest (JSON/Markdown/TXT, ex. ZAP, Nuclei ou sandbox Decepticon) como evidência para o item 36 (testes de segurança).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "report_path": {"type": "string"},
                "tool_name": {"type": "string", "default": "security-scanner"},
                "authorized_scope": {"type": "boolean", "description": "Confirma que o teste foi executado apenas em ambiente autorizado/próprio"},
            },
            "required": ["report_path", "authorized_scope"],
        },
    },
    {
        "name": "export_checklist",
        "description": "Exporta os 54 requisitos em Markdown ou JSON para documentação e revisão.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "format": {"type": "string", "enum": ["markdown", "json"], "default": "markdown"},
            },
        },
    },
]


def _handle_tool(name: str, args: dict[str, Any]) -> dict[str, Any]:
    data = _load_checklist()
    reqs: list[dict[str, Any]] = data["requirements"]

    if name == "list_requirements":
        cat = args.get("category")
        sev = args.get("severity")
        filtered = [
            r for r in reqs
            if (not cat or r["category"] == cat) and (not sev or r["severity"] == sev)
        ]
        return {
            "total": len(filtered),
            "categories": data["categories"],
            "requirements": [
                {"id": r["id"], "category": r["category"], "severity": r["severity"], "title": r["title"]}
                for r in filtered
            ],
        }

    if name == "get_requirement":
        req_id = int(args["id"])
        for r in reqs:
            if r["id"] == req_id:
                return r
        raise ValueError(f"Requisito {req_id} não encontrado (válido: 1-54).")

    if name == "scan_project":
        return scan_project(args["project_path"], bool(args.get("check_git_history", True)))

    if name == "verify_app":
        project_name = args["project_name"]
        scan_result = None
        auto_map: dict[int, dict[str, Any]] = {}
        if args.get("scan_path"):
            scan_result = scan_project(args["scan_path"], check_git_history=True)
            for k, v in scan_result["auto_status"].items():
                auto_map[int(k)] = v

        manual_map: dict[int, dict[str, Any]] = {}
        for item in args.get("assessments") or []:
            manual_map[int(item["id"])] = item

        items_out = []
        counts = {"passed": 0, "failed": 0, "partial": 0, "not_verified": 0}
        critical_gaps = []

        for r in reqs:
            rid = r["id"]
            if rid in manual_map:
                status = manual_map[rid]["status"]
                evidence = manual_map[rid].get("evidence", "")
                source = "manual"
            elif rid in auto_map:
                raw = auto_map[rid]["status"]
                status = "partial" if raw == "warning" else ("not_verified" if raw == "needs_review" else raw)
                evidence = auto_map[rid]["detail"]
                source = "auto_scan"
            else:
                status = "not_verified"
                evidence = "Aguardando verificação."
                source = "pending"

            counts[status] = counts.get(status, 0) + 1
            entry = {
                "id": rid,
                "title": r["title"],
                "category": r["category"],
                "severity": r["severity"],
                "status": status,
                "source": source,
                "evidence": evidence,
            }
            items_out.append(entry)
            if status in ("failed", "partial") and r["severity"] == "critical":
                critical_gaps.append(entry)

        score_pct = round(((counts["passed"] + 0.5 * counts["partial"]) / len(reqs)) * 100, 1)
        return {
            "project_name": project_name,
            "score_percent": score_pct,
            "summary": counts,
            "critical_gaps_first": critical_gaps,
            "items": items_out,
            "scan_summary": {
                "files_scanned": scan_result["files_scanned"],
                "findings_counts": {k: len(v) for k, v in scan_result["findings"].items()},
            } if scan_result else None,
        }

    if name == "import_security_report":
        if not args.get("authorized_scope"):
            raise ValueError("Recusado: apenas relatórios executados em ambiente próprio ou autorizado por escrito podem ser importados.")
        rpath = Path(args["report_path"]).expanduser().resolve()
        if not rpath.exists() or not rpath.is_file():
            raise FileNotFoundError(f"Relatório não encontrado: {rpath}")
        content = rpath.read_text(encoding="utf-8", errors="replace")
        preview = content[:1500]
        return {
            "requirement_id": 36,
            "requirement_title": "Testes de segurança",
            "tool_name": args.get("tool_name", "security-scanner"),
            "report_path": str(rpath),
            "bytes": len(content.encode("utf-8")),
            "suggested_assessment": {
                "id": 36,
                "status": "passed",
                "evidence": f"Relatório autorizado importado ({rpath.name}) via {args.get('tool_name', 'security-scanner')}.",
            },
            "preview": preview,
        }

    if name == "export_checklist":
        fmt = args.get("format", "markdown")
        if fmt == "json":
            return data
        lines = ["# Checklist de Verificação de App (54 Requisitos)", ""]
        by_cat: dict[str, list[dict[str, Any]]] = {}
        for r in reqs:
            by_cat.setdefault(r["category"], []).append(r)
        for cat_key, cat_title in data["categories"].items():
            lines.append(f"## {cat_title}")
            for r in by_cat.get(cat_key, []):
                lines.append(f"- [ ] **#{r['id']} ({r['severity']}) — {r['title']}**: {r['what_to_check']}")
            lines.append("")
        return {"format": "markdown", "content": "\n".join(lines)}

    raise ValueError(f"Ferramenta desconhecida: {name}")


def _process_message(msg: dict[str, Any]) -> dict[str, Any] | None:
    method = msg.get("method")
    msg_id = msg.get("id")
    params = msg.get("params") or {}

    # Notifications have no id and expect no reply
    if msg_id is None:
        return None

    try:
        if method == "initialize":
            client_ver = params.get("protocolVersion") or SUPPORTED_PROTOCOL_VERSION
            return {
                "jsonrpc": "2.0",
                "id": msg_id,
                "result": {
                    "protocolVersion": client_ver,
                    "capabilities": {"tools": {}},
                    "serverInfo": SERVER_INFO,
                },
            }
        if method == "ping":
            return {"jsonrpc": "2.0", "id": msg_id, "result": {}}
        if method == "tools/list":
            return {"jsonrpc": "2.0", "id": msg_id, "result": {"tools": TOOLS}}
        if method == "tools/call":
            tool_name = params.get("name", "")
            tool_args = params.get("arguments") or {}
            payload = _handle_tool(tool_name, tool_args)
            return {
                "jsonrpc": "2.0",
                "id": msg_id,
                "result": {
                    "content": [{"type": "text", "text": json.dumps(payload, ensure_ascii=False, indent=2)}],
                    "isError": False,
                },
            }
        return {
            "jsonrpc": "2.0",
            "id": msg_id,
            "error": {"code": -32601, "message": f"Method not found: {method}"},
        }
    except Exception as exc:  # noqa: BLE001
        if method == "tools/call":
            return {
                "jsonrpc": "2.0",
                "id": msg_id,
                "result": {
                    "content": [{"type": "text", "text": f"Erro: {exc}"}],
                    "isError": True,
                },
            }
        return {
            "jsonrpc": "2.0",
            "id": msg_id,
            "error": {"code": -32603, "message": str(exc)},
        }


def main() -> None:
    while True:
        line = sys.stdin.buffer.readline()
        if not line:
            break
        stripped = line.strip()
        if not stripped:
            continue

        # Support optional LSP-style Content-Length framing as fallback
        if stripped.lower().startswith(b"content-length:"):
            length = int(stripped.split(b":", 1)[1].strip())
            while True:
                hdr = sys.stdin.buffer.readline()
                if not hdr or hdr.strip() == b"":
                    break
            body = sys.stdin.buffer.read(length)
            raw_text = body.decode("utf-8")
            use_framing = True
        else:
            raw_text = stripped.decode("utf-8")
            use_framing = False

        try:
            msg = json.loads(raw_text)
        except json.JSONDecodeError as exc:
            resp = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": f"Parse error: {exc}"}}
            out = json.dumps(resp, ensure_ascii=False).encode("utf-8")
            sys.stdout.buffer.write(out + b"\n")
            sys.stdout.buffer.flush()
            continue

        resp = _process_message(msg)
        if resp is not None:
            encoded = json.dumps(resp, ensure_ascii=False).encode("utf-8")
            if use_framing:
                header = f"Content-Length: {len(encoded)}\r\n\r\n".encode("ascii")
                sys.stdout.buffer.write(header + encoded)
            else:
                sys.stdout.buffer.write(encoded + b"\n")
            sys.stdout.buffer.flush()


if __name__ == "__main__":
    main()
