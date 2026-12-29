import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import { setTimeout as delay } from "node:timers/promises";
import { fileURLToPath } from "node:url";
import { dirname, resolve } from "node:path";
import { chromium } from "playwright";

const webRoot = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const viteBin = resolve(webRoot, "node_modules/vite/bin/vite.js");
const server = spawn(process.execPath, [
  viteBin, "--host", "127.0.0.1", "--port", "4173", "--strictPort",
], { cwd: webRoot, stdio: ["ignore", "pipe", "pipe"] });

let browser;
let serverOutput = "";
server.stdout.on("data", (chunk) => { serverOutput += chunk.toString(); });
server.stderr.on("data", (chunk) => { serverOutput += chunk.toString(); });

async function waitForServer() {
  for (let attempt = 0; attempt < 40; attempt += 1) {
    if (server.exitCode !== null) {
      throw new Error(`Vite exited before becoming ready.\n${serverOutput}`);
    }
    try {
      const response = await fetch("http://127.0.0.1:4173/");
      if (response.ok) return;
    } catch {
      // The local Vite server is still starting.
    }
    await delay(250);
  }
  throw new Error(`Timed out waiting for Vite.\n${serverOutput}`);
}

try {
  await waitForServer();
  browser = await chromium.launch({
    headless: true,
    args: [
      "--use-gl=angle",
      "--use-angle=swiftshader",
      "--enable-webgl",
      "--ignore-gpu-blocklist",
      "--enable-unsafe-swiftshader",
    ],
  });

  const desktop = await browser.newPage({ viewport: { width: 1280, height: 800 } });
  const pageErrors = [];
  desktop.on("pageerror", (error) => pageErrors.push(error.message));
  await desktop.goto("http://127.0.0.1:4173/", { waitUntil: "networkidle" });
  await desktop.locator("#renderCanvas").waitFor({ state: "visible" });
  await desktop.waitForFunction(
    () => document.querySelector("#status")?.textContent.includes("Motor 3D listo"),
    null,
    { timeout: 15000 },
  );

  await desktop.locator('[data-camera="2"]').click();
  assert.match(await desktop.locator("#cameraLabel").textContent(), /Seguimiento cercano/);

  await desktop.locator("#pauseToggle").click();
  assert.equal((await desktop.locator("#status").textContent()).trim(), "Pausa manual");
  assert.equal((await desktop.locator("#pauseToggle").textContent()).trim(), "Continuar");
  await desktop.locator("#pauseToggle").click();
  assert.equal((await desktop.locator("#pauseToggle").textContent()).trim(), "Pausar");

  await desktop.keyboard.down("ArrowUp");
  await delay(700);
  await desktop.keyboard.up("ArrowUp");
  const desktopSpeed = Number((await desktop.locator("#speed").textContent()).trim());
  assert.ok(desktopSpeed > 0, "Keyboard acceleration should increase the speed.");

  const mobile = await browser.newPage({
    viewport: { width: 844, height: 390 },
    deviceScaleFactor: 1,
    isMobile: true,
    hasTouch: true,
  });
  mobile.on("pageerror", (error) => pageErrors.push(error.message));
  await mobile.goto("http://127.0.0.1:4173/", { waitUntil: "networkidle" });
  await mobile.waitForFunction(
    () => document.querySelector("#status")?.textContent.includes("Motor 3D listo"),
    null,
    { timeout: 15000 },
  );
  const accelerator = mobile.locator('[data-control="accelerate"]');
  const bounds = await accelerator.boundingBox();
  assert.ok(bounds, "The mobile accelerator should be visible.");
  const touch = await mobile.context().newCDPSession(mobile);
  await touch.send("Input.dispatchTouchEvent", {
    type: "touchStart",
    touchPoints: [{ x: bounds.x + bounds.width / 2, y: bounds.y + bounds.height / 2, id: 7 }],
  });
  await delay(700);
  await touch.send("Input.dispatchTouchEvent", { type: "touchEnd", touchPoints: [] });
  await touch.detach();
  const mobileSpeed = Number((await mobile.locator("#speed").textContent()).trim());
  assert.ok(mobileSpeed > 0, "Touch acceleration should increase the speed.");

  assert.deepEqual(pageErrors, [], "The browser should not report uncaught page errors.");
  console.log("OK: Playwright smoke tests passed (scene, cameras, pause/resume, keyboard and touch input).");
} finally {
  if (browser) await browser.close();
  server.kill("SIGTERM");
}
