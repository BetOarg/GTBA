import test from "node:test";
import assert from "node:assert/strict";
import { mkdtempSync, mkdirSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { validateVehicleManifest } from "../scripts/validate-vehicle-assets.js";

const validManifest = {
  schemaVersion: 1,
  coordinateSystem: "gltf-y-up",
  origin: "rear-axle-center-ground-plane",
  assets: [{
    vehicleId: "CAR-006",
    status: "placeholder",
    modelPath: null,
    unitScale: 1,
    rotationY: 0,
  }],
};

test("accepts the current explicit placeholder without requiring a GLB", () => {
  const root = mkdtempSync(join(tmpdir(), "gtba-vehicles-"));
  try {
    assert.deepEqual(validateVehicleManifest(validManifest, root), []);
  } finally {
    rmSync(root, { recursive: true, force: true });
  }
});

test("rejects duplicate IDs, invalid transforms and placeholder paths", () => {
  const invalid = structuredClone(validManifest);
  invalid.assets.push({ ...invalid.assets[0], unitScale: 0, modelPath: "/assets/vehicles/fake.glb" });
  const errors = validateVehicleManifest(invalid, tmpdir());
  assert.ok(errors.some((error) => error.includes("duplicado")));
  assert.ok(errors.some((error) => error.includes("unitScale")));
  assert.ok(errors.some((error) => error.includes("placeholder")));
});

test("rejects ready assets with traversal or non-GLB paths", () => {
  const invalid = structuredClone(validManifest);
  invalid.assets[0] = { ...invalid.assets[0], status: "ready", modelPath: "/assets/vehicles/../../secret.glb" };
  assert.ok(validateVehicleManifest(invalid, tmpdir()).some((error) => error.includes("modelPath")));
  invalid.assets[0].modelPath = "/assets/vehicles/model.gltf";
  assert.ok(validateVehicleManifest(invalid, tmpdir()).some((error) => error.includes("modelPath")));
});

test("rejects a ready GLB that is missing and accepts one that exists", () => {
  const root = mkdtempSync(join(tmpdir(), "gtba-vehicles-"));
  const vehicles = join(root, "assets", "vehicles");
  mkdirSync(vehicles, { recursive: true });
  const manifest = structuredClone(validManifest);
  manifest.assets[0] = { ...manifest.assets[0], status: "ready", modelPath: "/assets/vehicles/test.glb" };
  try {
    assert.ok(validateVehicleManifest(manifest, root).some((error) => error.includes("no existe")));
    writeFileSync(join(vehicles, "test.glb"), "test");
    assert.deepEqual(validateVehicleManifest(manifest, root), []);
  } finally {
    rmSync(root, { recursive: true, force: true });
  }
});
