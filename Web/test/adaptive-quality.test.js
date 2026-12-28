import test from "node:test";
import assert from "node:assert/strict";
import { createAdaptiveQuality, estimateInitialProfile } from "../src/adaptive-quality.js";

test("initial profile selects low for constrained memory or CPU", () => {
  assert.equal(estimateInitialProfile({ memory: 4, cores: 8 }), 0);
  assert.equal(estimateInitialProfile({ memory: 8, cores: 4 }), 0);
});

test("initial profile selects medium for touch devices and compact screens", () => {
  assert.equal(estimateInitialProfile({ memory: 8, cores: 8, coarsePointer: true }), 1);
  assert.equal(estimateInitialProfile({ memory: 8, cores: 8, screenMin: 390 }), 1);
});

test("initial profile selects high when capabilities are sufficient or unknown", () => {
  assert.equal(estimateInitialProfile({ memory: 8, cores: 8, screenMin: 1200 }), 2);
  assert.equal(estimateInitialProfile(), 2);
});

test("sustained low FPS degrades one profile after two samples", () => {
  let fps = 30;
  const applied = [];
  const engine = {
    setHardwareScalingLevel: (scale) => applied.push(scale),
    getFps: () => fps,
  };
  const label = { dataset: {} };
  const quality = createAdaptiveQuality(engine, label, { memory: 8, cores: 8, screenMin: 1200 });

  quality.update(2.5);
  assert.deepEqual(applied, [1.0]);
  quality.update(2.5);
  assert.deepEqual(applied, [1.0, 1.25]);
  assert.equal(label.dataset.profile, "medio");

  quality.update(2.5);
  quality.update(2.5);
  assert.deepEqual(applied, [1.0, 1.25, 1.75]);
  assert.equal(label.dataset.profile, "bajo");
});

test("sustained high FPS recovers gradually without skipping profiles", () => {
  let fps = 60;
  const applied = [];
  const engine = {
    setHardwareScalingLevel: (scale) => applied.push(scale),
    getFps: () => fps,
  };
  const quality = createAdaptiveQuality(engine, { dataset: {}, textContent: "" }, {
    memory: 4, cores: 4, screenMin: 390,
  });

  for (let i = 0; i < 6; i += 1) quality.update(2.5);
  assert.deepEqual(applied, [1.75, 1.25]);

  for (let i = 0; i < 6; i += 1) quality.update(2.5);
  assert.deepEqual(applied, [1.75, 1.25, 1.0]);
});
