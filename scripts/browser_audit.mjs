#!/usr/bin/env node
/**
 * Zero-dependency multi-viewport headless Chromium auditor (Node 22+ native CDP).
 * Serves a static directory over 127.0.0.1 (or targets --url), inspects rendered
 * viewports (390, 768, 1280, 1440, 1920), checks overflow, broken images, mobile
 * tap targets, hero above-the-fold framing, and console/runtime errors, and
 * optionally captures PNG screenshots for direct visual review.
 */

import { spawn } from "node:child_process";
import fs from "node:fs";
import http from "node:http";
import os from "node:os";
import path from "node:path";
import process from "node:process";

const VIEWPORTS = [
  { name: "mobile", width: 390, height: 844, mobile: true },
  { name: "tablet", width: 768, height: 1024, mobile: false },
  { name: "hero", width: 1280, height: 800, mobile: false },
  { name: "desktop", width: 1440, height: 900, mobile: false },
  { name: "ultrawide", width: 1920, height: 1080, mobile: false },
];

const MIME_TYPES = {
  ".html": "text/html; charset=utf-8",
  ".htm": "text/html; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".js": "text/javascript; charset=utf-8",
  ".mjs": "text/javascript; charset=utf-8",
  ".json": "application/json; charset=utf-8",
  ".svg": "image/svg+xml",
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".jpeg": "image/jpeg",
  ".webp": "image/webp",
  ".woff2": "font/woff2",
  ".mp4": "video/mp4",
};

function parseArgs(argv) {
  const args = {
    dir: null,
    url: null,
    screenshots: null,
    strict: false,
    format: "md",
    chrome: process.env.CHROME_PATH || null,
  };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === "--dir") args.dir = argv[++i];
    else if (a === "--url") args.url = argv[++i];
    else if (a === "--screenshots") args.screenshots = argv[++i];
    else if (a === "--strict") args.strict = true;
    else if (a === "--format") args.format = argv[++i] || "md";
    else if (a === "--chrome") args.chrome = argv[++i];
    else if (!a.startsWith("-") && !args.dir && !args.url) {
      if (/^https?:\/\//i.test(a)) args.url = a;
      else args.dir = a;
    }
  }
  return args;
}

function findBrowser(explicitPath) {
  if (explicitPath && fs.existsSync(explicitPath)) return explicitPath;
  const candidates =
    process.platform === "win32"
      ? [
          "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
          "C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe",
          path.join(process.env.LOCALAPPDATA || "", "Google\\Chrome\\Application\\chrome.exe"),
          "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe",
          "C:\\Program Files\\Microsoft\\Edge\\Application\\msedge.exe",
        ]
      : process.platform === "darwin"
        ? [
            "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
            "/Applications/Chromium.app/Contents/MacOS/Chromium",
            "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
          ]
        : [
            "/usr/bin/google-chrome",
            "/usr/bin/google-chrome-stable",
            "/usr/bin/chromium",
            "/usr/bin/chromium-browser",
            "/usr/bin/microsoft-edge",
          ];
  for (const c of candidates) {
    if (c && fs.existsSync(c)) return c;
  }
  return null;
}

function startStaticServer(rootDir) {
  const absRoot = path.resolve(rootDir);
  return new Promise((resolve, reject) => {
    const server = http.createServer((req, res) => {
      const urlPath = decodeURIComponent((req.url || "/").split("?")[0]);
      let rel = urlPath.replace(/^\/+/, "");
      if (!rel || rel.endsWith("/")) rel += "index.html";
      const candidate = path.resolve(absRoot, rel);
      if (!candidate.startsWith(absRoot)) {
        res.writeHead(403).end("Forbidden");
        return;
      }
      if (!fs.existsSync(candidate) || fs.statSync(candidate).isDirectory()) {
        res.writeHead(404).end("Not Found");
        return;
      }
      const ext = path.extname(candidate).toLowerCase();
      res.writeHead(200, { "Content-Type": MIME_TYPES[ext] || "application/octet-stream" });
      fs.createReadStream(candidate).pipe(res);
    });
    server.on("error", reject);
    server.listen(0, "127.0.0.1", () => {
      const addr = server.address();
      resolve({ server, url: `http://127.0.0.1:${addr.port}/` });
    });
  });
}

async function waitForWsUrl(port, timeoutMs = 15000) {
  const start = Date.now();
  while (Date.now() - start < timeoutMs) {
    try {
      const res = await fetch(`http://127.0.0.1:${port}/json/list`);
      if (res.ok) {
        const targets = await res.json();
        const page = targets.find((t) => t.type === "page" && t.webSocketDebuggerUrl);
        if (page) return page.webSocketDebuggerUrl;
      }
    } catch {
      // retry until browser binds port
    }
    await new Promise((r) => setTimeout(r, 150));
  }
  throw new Error("Timed out waiting for headless Chromium CDP endpoint");
}

class CDPClient {
  constructor(ws) {
    this.ws = ws;
    this.nextId = 1;
    this.pending = new Map();
    this.listeners = new Map();
    ws.addEventListener("message", (ev) => {
      const msg = JSON.parse(String(ev.data));
      if (msg.id && this.pending.has(msg.id)) {
        const { resolve, reject } = this.pending.get(msg.id);
        this.pending.delete(msg.id);
        if (msg.error) reject(new Error(msg.error.message || JSON.stringify(msg.error)));
        else resolve(msg.result);
      } else if (msg.method && this.listeners.has(msg.method)) {
        for (const fn of this.listeners.get(msg.method)) fn(msg.params || {});
      }
    });
  }
  on(method, fn) {
    if (!this.listeners.has(method)) this.listeners.set(method, []);
    this.listeners.get(method).push(fn);
  }
  send(method, params = {}) {
    const id = this.nextId++;
    return new Promise((resolve, reject) => {
      this.pending.set(id, { resolve, reject });
      this.ws.send(JSON.stringify({ id, method, params }));
    });
  }
  close() {
    this.ws.close();
  }
}

async function connectCDP(wsUrl) {
  const ws = new WebSocket(wsUrl);
  await new Promise((resolve, reject) => {
    ws.addEventListener("open", resolve, { once: true });
    ws.addEventListener("error", reject, { once: true });
  });
  return new CDPClient(ws);
}

const EVAL_PROBE = `(() => {
  const vw = window.innerWidth;
  const vh = window.innerHeight;
  const scrollW = document.documentElement.scrollWidth;
  const overflowPx = Math.max(0, scrollW - vw);

  const brokenImages = [];
  for (const img of document.querySelectorAll("img")) {
    if (!img.complete || img.naturalWidth === 0) {
      brokenImages.push(img.getAttribute("src") || "(no src)");
    }
  }

  const h1 = document.querySelector("h1");
  const h1Rect = h1 ? h1.getBoundingClientRect() : null;
  const primaryAction = document.querySelector("main button, main a, header button");
  const ctaRect = primaryAction ? primaryAction.getBoundingClientRect() : null;

  const smallTargets = [];
  if (vw <= 480) {
    for (const el of document.querySelectorAll("button, a[href], input:not([type='hidden'])")) {
      const r = el.getBoundingClientRect();
      if (r.width === 0 || r.height === 0) continue;
      if (el.classList.contains("skip-link")) continue;
      if (r.width < 44 || r.height < 44) {
        smallTargets.push({
          tag: el.tagName.toLowerCase(),
          text: (el.textContent || "").trim().slice(0, 32),
          width: Math.round(r.width),
          height: Math.round(r.height),
        });
      }
    }
  }

  return {
    vw,
    vh,
    overflowPx,
    brokenImages,
    hasH1: Boolean(h1Rect && h1Rect.width > 0 && h1Rect.height > 0),
    h1Bottom: h1Rect ? Math.round(h1Rect.bottom) : null,
    ctaBottom: ctaRect ? Math.round(ctaRect.bottom) : null,
    smallTargets,
  };
})()`;

async function runAudit(args) {
  const browserPath = findBrowser(args.chrome);
  if (!browserPath) {
    console.error("Error: No Chrome, Chromium, or Edge executable found. Set CHROME_PATH or --chrome.");
    return 2;
  }

  let serverInfo = null;
  let targetUrl = args.url;
  if (!targetUrl) {
    if (!args.dir) {
      console.error("Usage: node scripts/browser_audit.mjs --dir <path> | --url <http://...> [--screenshots <dir>] [--strict] [--format md|json]");
      return 2;
    }
    const stat = fs.statSync(args.dir);
    const serveDir = stat.isFile() ? path.dirname(args.dir) : args.dir;
    const entryFile = stat.isFile() ? path.basename(args.dir) : "index.html";
    serverInfo = await startStaticServer(serveDir);
    targetUrl = `${serverInfo.url}${entryFile === "index.html" ? "" : entryFile}`;
  }

  const debugPort = 9222 + Math.floor(Math.random() * 500);
  const profileDir = fs.mkdtempSync(path.join(os.tmpdir(), "wdm-cdp-"));
  const chromeArgs = [
    `--remote-debugging-port=${debugPort}`,
    `--user-data-dir=${profileDir}`,
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    "--disable-extensions",
    "about:blank",
  ];
  if (process.platform === "linux") chromeArgs.push("--no-sandbox", "--disable-dev-shm-usage");

  const proc = spawn(browserPath, chromeArgs, { stdio: "ignore" });
  const findings = [];
  const consoleErrors = [];
  const screenshotsSaved = [];

  try {
    const wsUrl = await waitForWsUrl(debugPort);
    const cdp = await connectCDP(wsUrl);
    await cdp.send("Page.enable");
    await cdp.send("Runtime.enable");
    await cdp.send("Network.enable");

    cdp.on("Runtime.exceptionThrown", (p) => {
      const text = p.exceptionDetails?.exception?.description || p.exceptionDetails?.text || "Runtime exception";
      consoleErrors.push(text);
    });
    cdp.on("Runtime.consoleAPICalled", (p) => {
      if (p.type === "error") {
        consoleErrors.push((p.args || []).map((a) => a.value || a.description || "").join(" "));
      }
    });

    if (args.screenshots) fs.mkdirSync(args.screenshots, { recursive: true });

    for (const vp of VIEWPORTS) {
      await cdp.send("Emulation.setDeviceMetricsOverride", {
        width: vp.width,
        height: vp.height,
        deviceScaleFactor: 1,
        mobile: vp.mobile,
      });

      const loaded = new Promise((resolve) => {
        const handler = () => resolve();
        cdp.on("Page.loadEventFired", handler);
        setTimeout(resolve, 6000);
      });
      await cdp.send("Page.navigate", { url: targetUrl });
      await loaded;
      await new Promise((r) => setTimeout(r, 250));

      const evalRes = await cdp.send("Runtime.evaluate", {
        expression: EVAL_PROBE,
        returnByValue: true,
      });
      const metrics = evalRes.result?.value || {};

      if (metrics.overflowPx > 1) {
        findings.push({
          severity: "ERROR",
          code: "HORIZONTAL_OVERFLOW",
          viewport: `${vp.width}x${vp.height}`,
          message: `Horizontal overflow of ${metrics.overflowPx}px detected.`,
        });
      }
      if (vp.name === "hero") {
        if (!metrics.hasH1) {
          findings.push({
            severity: "ERROR",
            code: "MISSING_H1",
            viewport: `${vp.width}x${vp.height}`,
            message: "No visible <h1> headline rendered.",
          });
        } else if (metrics.h1Bottom > vp.height) {
          findings.push({
            severity: "ERROR",
            code: "HERO_BELOW_FOLD",
            viewport: `${vp.width}x${vp.height}`,
            message: `<h1> extends to y=${metrics.h1Bottom}px, below the 800px fold.`,
          });
        }
        if (metrics.ctaBottom !== null && metrics.ctaBottom > vp.height) {
          findings.push({
            severity: "WARNING",
            code: "HERO_BELOW_FOLD",
            viewport: `${vp.width}x${vp.height}`,
            message: `Primary CTA bottom sits at y=${metrics.ctaBottom}px, below the 800px fold.`,
          });
        }
        for (const src of metrics.brokenImages || []) {
          findings.push({
            severity: "ERROR",
            code: "BROKEN_IMAGE",
            viewport: `${vp.width}x${vp.height}`,
            message: `Broken image failed to load: ${src}`,
          });
        }
      }
      if (vp.name === "mobile") {
        for (const t of metrics.smallTargets || []) {
          findings.push({
            severity: "ERROR",
            code: "MOBILE_TAP_TARGET",
            viewport: `${vp.width}x${vp.height}`,
            message: `<${t.tag}> "${t.text}" is ${t.width}x${t.height}px (minimum 44x44px on mobile).`,
          });
        }
      }

      if (args.screenshots) {
        const shot = await cdp.send("Page.captureScreenshot", { format: "png" });
        const outFile = path.join(args.screenshots, `${vp.name}-${vp.width}x${vp.height}.png`);
        fs.writeFileSync(outFile, Buffer.from(shot.data, "base64"));
        screenshotsSaved.push(outFile);
      }
    }

    for (const err of [...new Set(consoleErrors)]) {
      findings.push({
        severity: "ERROR",
        code: "CONSOLE_ERROR",
        viewport: "runtime",
        message: err,
      });
    }

    cdp.close();
  } finally {
    proc.kill();
    if (serverInfo) serverInfo.server.close();
    try {
      fs.rmSync(profileDir, { recursive: true, force: true });
    } catch {
      // ignore Windows temp lock cleanup lag
    }
  }

  const errors = findings.filter((f) => f.severity === "ERROR").length;
  const warnings = findings.filter((f) => f.severity === "WARNING").length;
  const report = {
    url: targetUrl,
    browser: path.basename(browserPath),
    viewports_checked: VIEWPORTS.map((v) => `${v.width}x${v.height}`),
    screenshots: screenshotsSaved,
    passed: errors === 0,
    summary: { error_count: errors, warning_count: warnings },
    findings,
  };

  if (args.format === "json") {
    console.log(JSON.stringify(report, null, 2));
  } else {
    console.log(`# Browser Multi-Viewport Audit: ${report.passed ? "PASS" : "FAIL"}\n`);
    console.log(`- **URL:** \`${report.url}\` (${report.browser})`);
    console.log(`- **Viewports:** ${report.viewports_checked.join(", ")}`);
    console.log(`- **Errors:** ${errors} | **Warnings:** ${warnings}`);
    if (findings.length) {
      console.log("\n| Severity | Code | Viewport | Detail |\n|---|---|---|---|");
      for (const f of findings) {
        console.log(`| ${f.severity} | \`${f.code}\` | \`${f.viewport}\` | ${f.message.replace(/\|/g, "\\|")} |`);
      }
    } else {
      console.log("\nAll rendered multi-viewport checks passed.");
    }
  }

  return args.strict && errors > 0 ? 1 : 0;
}

runAudit(parseArgs(process.argv.slice(2)))
  .then((code) => process.exit(code))
  .catch((err) => {
    console.error(`Browser audit error: ${err.message}`);
    process.exit(2);
  });
