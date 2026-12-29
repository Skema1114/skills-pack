/**
 * Minimal Chrome DevTools Protocol (CDP) client using Node 24 built-in WebSocket.
 * Zero external dependencies.
 */
import { spawn } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";

const CHROME_CANDIDATES = [
  process.env.CHROME_PATH,
  "/usr/bin/google-chrome",
  "/usr/bin/chromium",
  "/usr/bin/chromium-browser",
  "/usr/local/bin/chrome",
].filter(Boolean);

export function findChromeBinary() {
  for (const candidate of CHROME_CANDIDATES) {
    if (fs.existsSync(candidate)) return candidate;
  }
  throw new Error(
    `Navegador Chromium/Chrome não encontrado. Defina CHROME_PATH ou instale google-chrome.`
  );
}

export async function launchHeadlessChrome() {
  const chromePath = findChromeBinary();
  const userDataDir = fs.mkdtempSync(path.join(os.tmpdir(), "mcp-mobile-layout-"));

  const proc = spawn(
    chromePath,
    [
      "--headless=new",
      "--disable-gpu",
      "--no-sandbox",
      "--disable-dev-shm-usage",
      "--disable-extensions",
      "--disable-background-networking",
      "--remote-debugging-port=0",
      `--user-data-dir=${userDataDir}`,
      "about:blank",
    ],
    { stdio: ["ignore", "pipe", "pipe"] }
  );

  const wsUrl = await new Promise((resolve, reject) => {
    let stderrBuf = "";
    const timer = setTimeout(() => {
      reject(new Error(`Timeout aguardando Chrome DevTools: ${stderrBuf}`));
    }, 15000);

    proc.stderr.on("data", (chunk) => {
      stderrBuf += chunk.toString("utf8");
      const match = stderrBuf.match(/DevTools listening on (ws:\/\/[^\s]+)/);
      if (match) {
        clearTimeout(timer);
        resolve(match[1]);
      }
    });

    proc.on("error", (err) => {
      clearTimeout(timer);
      reject(err);
    });

    proc.on("exit", (code) => {
      clearTimeout(timer);
      reject(new Error(`Chrome encerrou prematuramente (código ${code}): ${stderrBuf}`));
    });
  });

  // Fetch page target WebSocket URL
  const parsed = new URL(wsUrl);
  const listRes = await fetch(`http://${parsed.host}/json/list`);
  const targets = await listRes.json();
  const pageTarget = targets.find((t) => t.type === "page") || targets[0];
  if (!pageTarget?.webSocketDebuggerUrl) {
    proc.kill("SIGKILL");
    throw new Error("Nenhum target de página CDP encontrado.");
  }

  const ws = new WebSocket(pageTarget.webSocketDebuggerUrl);
  await new Promise((resolve, reject) => {
    ws.addEventListener("open", resolve, { once: true });
    ws.addEventListener("error", (e) => reject(new Error(e.message || "Erro WebSocket CDP")), {
      once: true,
    });
  });

  let nextId = 1;
  const pending = new Map();
  const eventListeners = new Map();

  ws.addEventListener("message", (event) => {
    const msg = JSON.parse(event.data.toString());
    if (msg.id && pending.has(msg.id)) {
      const { resolve, reject } = pending.get(msg.id);
      pending.delete(msg.id);
      if (msg.error) reject(new Error(`${msg.error.message} (${msg.error.code})`));
      else resolve(msg.result);
    } else if (msg.method && eventListeners.has(msg.method)) {
      for (const cb of eventListeners.get(msg.method)) cb(msg.params);
    }
  });

  function send(method, params = {}) {
    const id = nextId++;
    return new Promise((resolve, reject) => {
      const timer = setTimeout(() => {
        pending.delete(id);
        reject(new Error(`CDP timeout em ${method}`));
      }, 20000);
      pending.set(id, {
        resolve: (res) => {
          clearTimeout(timer);
          resolve(res);
        },
        reject: (err) => {
          clearTimeout(timer);
          reject(err);
        },
      });
      ws.send(JSON.stringify({ id, method, params }));
    });
  }

  function onceEvent(method, timeoutMs = 15000) {
    return new Promise((resolve, reject) => {
      const timer = setTimeout(() => {
        const list = eventListeners.get(method);
        if (list) eventListeners.set(method, list.filter((fn) => fn !== handler));
        reject(new Error(`Timeout aguardando evento CDP ${method}`));
      }, timeoutMs);

      function handler(params) {
        clearTimeout(timer);
        const list = eventListeners.get(method);
        if (list) eventListeners.set(method, list.filter((fn) => fn !== handler));
        resolve(params);
      }

      const arr = eventListeners.get(method) || [];
      arr.push(handler);
      eventListeners.set(method, arr);
    });
  }

  async function close() {
    try {
      ws.close();
    } catch {
      // ignore
    }
    try {
      proc.kill("SIGKILL");
    } catch {
      // ignore
    }
    try {
      fs.rmSync(userDataDir, { recursive: true, force: true });
    } catch {
      // ignore
    }
  }

  return { send, onceEvent, close };
}
