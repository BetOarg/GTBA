import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const manifestUrl = new URL("../src/vehicle-asset-manifest.json", import.meta.url);
const manifest = JSON.parse(readFileSync(manifestUrl, "utf8"));

test("vehicle manifest declares the GLB coordinate and origin contract", () => {
  assert.equal(manifest.schemaVersion, 1);
  assert.equal(manifest.coordinateSystem, "gltf-y-up");
  assert.equal(manifest.origin, "rear-axle-center-ground-plane");
});

test("first priority vehicle remains an explicit placeholder until a real GLB exists", () => {
  const asset = manifest.assets.find((entry) => entry.vehicleId === "CAR-006");
  assert.ok(asset);
  assert.equal(asset.status, "placeholder");
  assert.equal(asset.modelPath, null);
  assert.equal(asset.unitScale, 1);
});
