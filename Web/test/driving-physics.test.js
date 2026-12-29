import test from "node:test";
import assert from "node:assert/strict";
import {
  createDrivingState,
  stepDrivingSimulation,
} from "../src/driving-physics.js";

const neutral = {};

test("creates a deterministic stationary driving state", () => {
  assert.deepEqual(createDrivingState(), {
    x: 0, z: 0, yaw: 0, speed: 0, steering: 0,
  });
});

test("accelerates and advances along the initial forward axis", () => {
  const next = stepDrivingSimulation(createDrivingState(), { accelerate: true }, 0.05);
  assert.ok(next.speed > 0);
  assert.ok(next.z > 0);
  assert.equal(next.x, 0);
});

test("braking slows forward motion to zero", () => {
  const forward = stepDrivingSimulation(
    { ...createDrivingState(), speed: 0.2 },
    { brake: true },
    0.05,
  );
  assert.equal(forward.speed, 0);
});

test("holding brake after stopping engages reverse", () => {
  const reverse = stepDrivingSimulation(
    createDrivingState(),
    { brake: true },
    0.05,
  );
  assert.equal(reverse.speed, -0.225);
  assert.ok(reverse.z < 0);
});

test("brake input continues reverse motion when already moving backward", () => {
  const reverse = stepDrivingSimulation(
    { ...createDrivingState(), speed: -2 },
    { brake: true },
    0.05,
  );
  assert.equal(reverse.speed, -2.225);
});

test("caps forward and reverse speed", () => {
  const fast = stepDrivingSimulation(
    { ...createDrivingState(), speed: 27.9 },
    { accelerate: true },
    0.05,
  );
  const reverse = stepDrivingSimulation(
    { ...createDrivingState(), speed: -100 },
    neutral,
    0.05,
  );
  assert.equal(fast.speed, 28);
  assert.equal(reverse.speed, -5.5);
});

test("applies gradual drag and stronger handbrake drag", () => {
  const state = { ...createDrivingState(), speed: 10 };
  const rolling = stepDrivingSimulation(state, neutral, 0.05);
  const handbrake = stepDrivingSimulation(state, { handbrake: true }, 0.05);
  assert.ok(rolling.speed < 10);
  assert.ok(handbrake.speed < rolling.speed);
});

test("steering changes heading progressively while moving", () => {
  const first = stepDrivingSimulation(
    { ...createDrivingState(), speed: 10 },
    { right: true },
    0.05,
  );
  const second = stepDrivingSimulation(first, { right: true }, 0.05);
  assert.ok(first.steering > 0);
  assert.ok(second.yaw > first.yaw);
  assert.ok(second.x > first.x);
});

test("steering does not rotate a stationary vehicle", () => {
  const next = stepDrivingSimulation(createDrivingState(), { left: true }, 0.05);
  assert.equal(next.yaw, 0);
});

test("rejects invalid delta time", () => {
  assert.throws(
    () => stepDrivingSimulation(createDrivingState(), neutral, -0.1),
    /deltaSeconds/,
  );
  assert.throws(
    () => stepDrivingSimulation(createDrivingState(), neutral, Number.NaN),
    /deltaSeconds/,
  );
});

test("caps a long frame delta to avoid a large simulation jump", () => {
  const a = stepDrivingSimulation(createDrivingState(), { accelerate: true }, 0.05);
  const b = stepDrivingSimulation(createDrivingState(), { accelerate: true }, 2);
  assert.deepEqual(b, a);
});
