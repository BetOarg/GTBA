import test from "node:test";
import assert from "node:assert/strict";
import { createTrafficState, stepTrafficSimulation } from "../src/traffic-simulation.js";

test("creates deterministic traffic with lane separation", () => {
  const traffic = createTrafficState(4);
  assert.equal(traffic.length, 4);
  assert.deepEqual(traffic.map((v) => v.lane), [0, 1, 0, 1]);
  assert.deepEqual(traffic, createTrafficState(4));
});

test("advances traffic and keeps speed bounded", () => {
  const traffic = createTrafficState(4);
  const next = stepTrafficSimulation(traffic, 0.05);
  assert.ok(next[0].z > traffic[0].z);
  assert.ok(next.every((v) => v.speed >= 4.5 && v.speed <= 10));
  assert.notEqual(next[0].z, traffic[0].z);
});

test("limits following speed when a vehicle is too close", () => {
  const vehicles = [
    { id: 0, lane: 0, z: 0, speed: 9, length: 4.2 },
    { id: 1, lane: 0, z: 10, speed: 4.5, length: 4.2 },
  ];
  const next = stepTrafficSimulation(vehicles, 0.05);
  assert.ok(next[0].speed < 9);
});

test("wraps vehicles around the test road boundary", () => {
  const vehicles = [{ id: 0, lane: 0, z: 87.9, speed: 10, length: 4.2 }];
  const next = stepTrafficSimulation(vehicles, 0.05);
  assert.ok(next[0].z < -88);
});

test("rejects invalid counts and delta times", () => {
  assert.throws(() => createTrafficState(-1), /count/);
  assert.throws(() => stepTrafficSimulation([], -0.1), /deltaSeconds/);
});
