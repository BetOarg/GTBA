import test from "node:test";
import assert from "node:assert/strict";
import {
  attachVehicleAsset,
  findVehicleAsset,
  splitVehicleModelPath,
} from "../src/vehicle-assets.js";

function fakeNode() {
  return {
    parent: null,
    rotation: { y: 0 },
    scaling: { value: 1, setAll(value) { this.value = value; } },
  };
}

test("finds the requested vehicle and returns null when absent", () => {
  const manifest = { assets: [{ vehicleId: "CAR-006", status: "placeholder" }] };
  assert.equal(findVehicleAsset(manifest, "CAR-006").status, "placeholder");
  assert.equal(findVehicleAsset(manifest, "CAR-999"), null);
  assert.equal(findVehicleAsset({}, "CAR-006"), null);
});

test("splits a local GLB path into root URL and file name", () => {
  assert.deepEqual(splitVehicleModelPath("/assets/vehicles/car-006.glb"), {
    rootUrl: "/assets/vehicles/",
    fileName: "car-006.glb",
  });
});

test("rejects external, traversing and non-GLB model paths", () => {
  for (const path of [
    "https://example.com/car.glb",
    "/assets/vehicles/../../private.glb",
    "/assets/vehicles/car.gltf",
    "/assets/vehicles\\car.glb",
  ]) {
    assert.throws(() => splitVehicleModelPath(path));
  }
});

test("keeps the placeholder visible and skips import for placeholder assets", async () => {
  let importCalls = 0;
  const placeholder = { enabled: true, setEnabled(value) { this.enabled = value; } };
  const result = await attachVehicleAsset({
    asset: { status: "placeholder", modelPath: null },
    vehicleRoot: fakeNode(),
    placeholderMeshes: [placeholder],
    importModel: async () => { importCalls += 1; return { rootNodes: [fakeNode()] }; },
    createRoot: fakeNode,
  });
  assert.equal(result.status, "placeholder");
  assert.equal(importCalls, 0);
  assert.equal(placeholder.enabled, true);
});

test("attaches a ready GLB and hides the temporary geometry only after import succeeds", async () => {
  const vehicleRoot = fakeNode();
  const placeholder = { enabled: true, setEnabled(value) { this.enabled = value; } };
  const importedRoot = fakeNode();
  const asset = {
    vehicleId: "CAR-006",
    status: "ready",
    modelPath: "/assets/vehicles/car-006.glb",
    unitScale: 0.01,
    rotationY: Math.PI / 2,
  };
  let requestedPath;
  const result = await attachVehicleAsset({
    asset,
    vehicleRoot,
    placeholderMeshes: [placeholder],
    importModel: async (rootUrl, fileName) => {
      requestedPath = [rootUrl, fileName];
      return { rootNodes: [importedRoot] };
    },
    createRoot: fakeNode,
  });

  assert.equal(result.status, "ready");
  assert.equal(result.root.parent, vehicleRoot);
  assert.equal(result.root.scaling.value, 0.01);
  assert.equal(result.root.rotation.y, Math.PI / 2);
  assert.equal(importedRoot.parent, result.root);
  assert.deepEqual(requestedPath, ["/assets/vehicles/", "car-006.glb"]);
  assert.equal(placeholder.enabled, false);
});

test("preserves placeholder geometry when the GLB import fails", async () => {
  const placeholder = { enabled: true, setEnabled(value) { this.enabled = value; } };
  await assert.rejects(() => attachVehicleAsset({
    asset: {
      status: "ready",
      modelPath: "/assets/vehicles/car-006.glb",
      unitScale: 1,
      rotationY: 0,
    },
    vehicleRoot: fakeNode(),
    placeholderMeshes: [placeholder],
    importModel: async () => { throw new Error("network"); },
    createRoot: fakeNode,
  }), /network/);
  assert.equal(placeholder.enabled, true);
});
