#!/usr/bin/env node
/**
 * MCP server (stdio JSON-RPC 2.0, zero external dependencies) for automated mobile layout,
 * font-scaling overflow, touch-target (Fitts), and responsiveness (Doherty) checks via Chrome CDP.
 */
import fs from "node:fs";
import path from "node:path";
import { launchHeadlessChrome } from "./cdp.mjs";

const SERVER_INFO = {
  name: "mobile-layout-tester",
  version: "1.0.0",
};

const DEVICE_PRESETS = {
  "android-compact": { name: "Android Compact", width: 360, height: 800, dpr: 2, mobile: true },
  "iphone-se": { name: "iPhone SE", width: 375, height: 667, dpr: 2, mobile: true },
  "iphone-15": { name: "iPhone 15", width: 390, height: 844, dpr: 3, mobile: true },
  "pixel-8": { name: "Pixel 8", width: 412, height: 915, dpr: 2.625, mobile: true },
  "iphone-16-pro-max": { name: "iPhone 16 Pro Max", width: 440, height: 956, dpr: 3, mobile: true },
  "tablet-portrait": { name: "Tablet Portrait", width: 768, height: 1024, dpr: 2, mobile: true },
};

const DEFAULT_DEVICES = ["android-compact", "iphone-15", "pixel-8"];
const DEFAULT_FONT_SCALES = [1.0, 1.5];

const TOOLS = [
  {
    name: "list_device_presets",
    description:
      "Lista os presets de aparelhos Android/iOS e escalas de fonte acessíveis suportados pelo testador de responsividade.",
    inputSchema: { type: "object", properties: {} },
  },
  {
    name: "test_mobile_layout",
    description:
      "Executa testes reais em Chrome headless combinando aparelhos mobile e escalas de fonte (ex.: 1.0 e 1.5x) para detectar overflow horizontal, texto cortado/estourado, alvos de toque menores que 44x44px (Lei de Fitts) e tempo de carga (Limiar de Doherty).",
    inputSchema: {
      type: "object",
      properties: {
        url: { type: "string", description: "URL http(s):// ou file:// para testar" },
        devices: {
          type: "array",
          items: { type: "string" },
          description: "IDs dos presets (padrão: android-compact, iphone-15, pixel-8)",
        },
        font_scales: {
          type: "array",
          items: { type: "number" },
          description: "Fatores de escala da fonte raiz, ex.: [1.0, 1.5, 2.0]",
        },
        wait_ms: { type: "integer", default: 400, description: "Espera extra após load (ms)" },
        capture_screenshots: { type: "boolean", default: false },
        screenshot_dir: {
          type: "string",
          description: "Diretório para salvar screenshots quando capture_screenshots=true",
        },
      },
      required: ["url"],
    },
  },
  {
    name: "check_single_viewport",
    description:
      "Inspeciona um único viewport e escala de fonte em detalhe, retornando seletores CSS com overflow, texto cortado ou alvos de toque pequenos.",
    inputSchema: {
      type: "object",
      properties: {
        url: { type: "string" },
        width: { type: "integer", default: 390 },
        height: { type: "integer", default: 844 },
        font_scale: { type: "number", default: 1.0 },
        mobile: { type: "boolean", default: true },
        wait_ms: { type: "integer", default: 400 },
        screenshot_path: { type: "string", description: "Caminho opcional (.png) para salvar captura" },
      },
      required: ["url"],
    },
  },
];

const AUDIT_SCRIPT = `(fontScale, targetWidth) => {
  const vw = targetWidth || window.innerWidth;
  const vh = window.innerHeight;
  const docEl = document.documentElement;
  const scrollWidth = Math.max(
    docEl.scrollWidth,
    document.body ? document.body.scrollWidth : 0,
    window.innerWidth
  );
  const horizontalOverflowPx = Math.max(0, scrollWidth - vw);

  function shortSelector(el) {
    if (!el || !el.tagName) return "unknown";
    let sel = el.tagName.toLowerCase();
    if (el.id) return sel + "#" + el.id;
    const cls = typeof el.className === "string"
      ? el.className.trim().split(/\\s+/).filter(Boolean).slice(0, 2).join(".")
      : "";
    if (cls) sel += "." + cls;
    return sel;
  }

  function isVisible(el) {
    const st = window.getComputedStyle(el);
    if (st.display === "none" || st.visibility === "hidden" || parseFloat(st.opacity) === 0) return false;
    const r = el.getBoundingClientRect();
    return r.width > 0 && r.height > 0;
  }

  const overflowElements = [];
  const clippedTextElements = [];
  const smallTouchTargets = [];
  const offscreenInteractive = [];

  for (const el of document.querySelectorAll("*")) {
    if (!isVisible(el)) continue;
    const r = el.getBoundingClientRect();
    const st = window.getComputedStyle(el);

    if (r.right > vw + 2 || r.left < -2) {
      if (overflowElements.length < 15 && el !== document.body && el !== docEl) {
        overflowElements.push({
          selector: shortSelector(el),
          left: Math.round(r.left),
          right: Math.round(r.right),
          viewportWidth: vw,
          text: (el.innerText || "").trim().slice(0, 50),
        });
      }
    }

    const hasDirectText = Array.from(el.childNodes).some(
      (n) => n.nodeType === 3 && n.textContent && n.textContent.trim().length > 0
    );
    if (hasDirectText && (st.overflowX !== "visible" || st.overflowY !== "visible")) {
      const clipX = el.scrollWidth > el.clientWidth + 2;
      const clipY = el.scrollHeight > el.clientHeight + 3;
      if ((clipX || clipY) && clippedTextElements.length < 15) {
        clippedTextElements.push({
          selector: shortSelector(el),
          clipX,
          clipY,
          clientSize: [el.clientWidth, el.clientHeight],
          scrollSize: [el.scrollWidth, el.scrollHeight],
          text: (el.innerText || "").trim().slice(0, 60),
        });
      }
    }
  }

  const interactiveSel = 'a[href], button, input:not([type="hidden"]), select, textarea, [role="button"], [tabindex]';
  for (const el of document.querySelectorAll(interactiveSel)) {
    if (!isVisible(el)) continue;
    const r = el.getBoundingClientRect();
    if ((r.width < 44 || r.height < 44) && smallTouchTargets.length < 20) {
      smallTouchTargets.push({
        selector: shortSelector(el),
        width: Math.round(r.width),
        height: Math.round(r.height),
        label: (el.innerText || el.getAttribute("aria-label") || el.getAttribute("placeholder") || "").trim().slice(0, 40),
      });
    }
    if ((r.right > vw + 1 || r.left < -1) && offscreenInteractive.length < 10) {
      offscreenInteractive.push({
        selector: shortSelector(el),
        left: Math.round(r.left),
        right: Math.round(r.right),
        label: (el.innerText || el.getAttribute("aria-label") || "").trim().slice(0, 40),
      });
    }
  }

  const nav = performance.getEntriesByType("navigation")[0];
  const paints = performance.getEntriesByType("paint");
  const fcp = paints.find((p) => p.name === "first-contentful-paint");

  return {
    fontScaleApplied: fontScale,
    viewport: { width: vw, height: vh },
    documentScrollWidth: scrollWidth,
    horizontalOverflowPx,
    overflowElements,
    clippedTextElements,
    smallTouchTargetsCount: smallTouchTargets.length,
    smallTouchTargets,
    offscreenInteractive,
    timingMs: {
      domContentLoaded: nav ? Math.round(nav.domContentLoadedEventEnd) : null,
      loadEvent: nav ? Math.round(nav.loadEventEnd) : null,
      firstContentfulPaint: fcp ? Math.round(fcp.startTime) : null,
    },
  };
}`;

async function runViewportCheck(cdp, opts) {
  const { url, width, height, dpr = 2, mobile = true, fontScale = 1.0, waitMs = 400, screenshotPath } = opts;

  await cdp.send("Page.enable");
  await cdp.send("Runtime.enable");
  await cdp.send("Emulation.setDeviceMetricsOverride", {
    width,
    height,
    deviceScaleFactor: dpr,
    mobile,
  });

  const loadPromise = cdp.onceEvent("Page.loadEventFired", 15000).catch(() => null);
  await cdp.send("Page.navigate", { url });
  await loadPromise;

  // Apply root font-size scaling to simulate user accessibility font size
  await cdp.send("Runtime.evaluate", {
    expression: `(() => {
      document.documentElement.style.fontSize = (${Number(fontScale)} * 100) + '%';
    })()`,
  });

  if (waitMs > 0) {
    await new Promise((r) => setTimeout(r, waitMs));
  }

  const evalRes = await cdp.send("Runtime.evaluate", {
    expression: `(${AUDIT_SCRIPT})(${Number(fontScale)}, ${Number(width)})`,
    returnByValue: true,
  });

  const report = evalRes?.result?.value || {};
  if (screenshotPath) {
    const shot = await cdp.send("Page.captureScreenshot", { format: "png" });
    fs.mkdirSync(path.dirname(screenshotPath), { recursive: true });
    fs.writeFileSync(screenshotPath, Buffer.from(shot.data, "base64"));
    report.screenshotPath = screenshotPath;
  }

  const issues = [];
  if ((report.horizontalOverflowPx || 0) > 0) {
    issues.push(`Overflow horizontal de ${report.horizontalOverflowPx}px`);
  }
  if ((report.clippedTextElements || []).length > 0) {
    issues.push(`${report.clippedTextElements.length} texto(s) cortado(s) ou estourando container`);
  }
  if ((report.offscreenInteractive || []).length > 0) {
    issues.push(`${report.offscreenInteractive.length} controle(s) interativo(s) saindo da tela`);
  }
  if ((report.smallTouchTargetsCount || 0) > 0) {
    issues.push(`${report.smallTouchTargetsCount} alvo(s) de toque < 44x44px (Lei de Fitts)`);
  }
  const fcp = report.timingMs?.firstContentfulPaint;
  if (typeof fcp === "number" && fcp > 500) {
    issues.push(`FCP de ${fcp}ms acima do Limiar de Doherty (500ms)`);
  }

  report.passed =
    (report.horizontalOverflowPx || 0) === 0 &&
    (report.clippedTextElements || []).length === 0 &&
    (report.offscreenInteractive || []).length === 0;
  report.issuesSummary = issues;
  return report;
}

async function handleTool(name, args) {
  if (name === "list_device_presets") {
    return {
      presets: DEVICE_PRESETS,
      default_devices: DEFAULT_DEVICES,
      recommended_font_scales: [1.0, 1.25, 1.5, 2.0],
    };
  }

  if (name === "check_single_viewport") {
    const cdp = await launchHeadlessChrome();
    try {
      return await runViewportCheck(cdp, {
        url: args.url,
        width: Number(args.width ?? 390),
        height: Number(args.height ?? 844),
        mobile: args.mobile ?? true,
        fontScale: Number(args.font_scale ?? 1.0),
        waitMs: Number(args.wait_ms ?? 400),
        screenshotPath: args.screenshot_path,
      });
    } finally {
      await cdp.close();
    }
  }

  if (name === "test_mobile_layout") {
    const deviceIds = Array.isArray(args.devices) && args.devices.length ? args.devices : DEFAULT_DEVICES;
    const fontScales =
      Array.isArray(args.font_scales) && args.font_scales.length ? args.font_scales : DEFAULT_FONT_SCALES;
    const waitMs = Number(args.wait_ms ?? 400);
    const capture = Boolean(args.capture_screenshots);
    const shotDir = args.screenshot_dir ? path.resolve(args.screenshot_dir) : null;

    const cdp = await launchHeadlessChrome();
    try {
      const matrix = [];
      for (const devId of deviceIds) {
        const preset = DEVICE_PRESETS[devId];
        if (!preset) {
          throw new Error(`Preset desconhecido: ${devId}. Use list_device_presets.`);
        }
        for (const scale of fontScales) {
          const screenshotPath =
            capture && shotDir
              ? path.join(shotDir, `${devId}-font-${String(scale).replace(".", "_")}x.png`)
              : undefined;
          const res = await runViewportCheck(cdp, {
            url: args.url,
            width: preset.width,
            height: preset.height,
            dpr: preset.dpr,
            mobile: preset.mobile,
            fontScale: Number(scale),
            waitMs,
            screenshotPath,
          });
          matrix.push({
            device: devId,
            deviceName: preset.name,
            ...res,
          });
        }
      }

      const failedCases = matrix.filter((m) => !m.passed);
      return {
        url: args.url,
        total_runs: matrix.length,
        passed_runs: matrix.length - failedCases.length,
        failed_runs: failedCases.length,
        overall_passed: failedCases.length === 0,
        results: matrix,
      };
    } finally {
      await cdp.close();
    }
  }

  throw new Error(`Ferramenta desconhecida: ${name}`);
}

async function processMessage(msg) {
  const { id, method, params = {} } = msg;
  if (id === undefined || id === null) return null;

  try {
    if (method === "initialize") {
      return {
        jsonrpc: "2.0",
        id,
        result: {
          protocolVersion: params.protocolVersion || "2024-11-05",
          capabilities: { tools: {} },
          serverInfo: SERVER_INFO,
        },
      };
    }
    if (method === "ping") return { jsonrpc: "2.0", id, result: {} };
    if (method === "tools/list") return { jsonrpc: "2.0", id, result: { tools: TOOLS } };
    if (method === "tools/call") {
      const payload = await handleTool(params.name || "", params.arguments || {});
      return {
        jsonrpc: "2.0",
        id,
        result: {
          content: [{ type: "text", text: JSON.stringify(payload, null, 2) }],
          isError: false,
        },
      };
    }
    return { jsonrpc: "2.0", id, error: { code: -32601, message: `Method not found: ${method}` } };
  } catch (err) {
    if (method === "tools/call") {
      return {
        jsonrpc: "2.0",
        id,
        result: {
          content: [{ type: "text", text: `Erro: ${err.message}` }],
          isError: true,
        },
      };
    }
    return { jsonrpc: "2.0", id, error: { code: -32603, message: err.message } };
  }
}

let buffer = "";
let queue = Promise.resolve();

async function handleLine(line) {
  let msg;
  try {
    msg = JSON.parse(line);
  } catch (err) {
    process.stdout.write(
      JSON.stringify({ jsonrpc: "2.0", id: null, error: { code: -32700, message: err.message } }) + "\n"
    );
    return;
  }
  const resp = await processMessage(msg);
  if (resp) {
    process.stdout.write(JSON.stringify(resp) + "\n");
  }
}

process.stdin.setEncoding("utf8");
process.stdin.on("data", (chunk) => {
  buffer += chunk;
  while (true) {
    const nl = buffer.indexOf("\n");
    if (nl === -1) break;
    const line = buffer.slice(0, nl).trim();
    buffer = buffer.slice(nl + 1);
    if (!line) continue;
    queue = queue.then(() => handleLine(line)).catch((err) => {
      process.stderr.write(`Erro interno MCP: ${err.stack || err.message}\n`);
    });
  }
});
