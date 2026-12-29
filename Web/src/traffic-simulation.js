const DEFAULTS = Object.freeze({
  laneCenters: [-4.5, 4.5],
  cruiseSpeed: 7.5,
  minSpeed: 4.5,
  maxSpeed: 10,
  acceleration: 1.8,
  headwaySeconds: 2.2,
  minGap: 7,
  worldStart: -88,
  worldEnd: 88,
});

export function createTrafficState(count = 4, tuning = {}) {
  if (!Number.isInteger(count) || count < 0 || count > 20) {
    throw new RangeError("count debe ser un entero entre 0 y 20.");
  }
  const config = { ...DEFAULTS, ...tuning };
  return Array.from({ length: count }, (_, index) => ({
    id: index,
    lane: index % config.laneCenters.length,
    z: config.worldStart + (index * 37) % (config.worldEnd - config.worldStart),
    speed: config.minSpeed + ((index * 7) % 10) / 10 * (config.maxSpeed - config.minSpeed),
    length: 4.2,
  }));
}

export function stepTrafficSimulation(vehicles, deltaSeconds, tuning = {}) {
  if (!Number.isFinite(deltaSeconds) || deltaSeconds < 0) {
    throw new RangeError("deltaSeconds debe ser un número finito no negativo.");
  }
  const config = { ...DEFAULTS, ...tuning };
  const dt = Math.min(deltaSeconds, 0.05);
  const next = vehicles.map((vehicle) => ({ ...vehicle }));
  for (let i = 0; i < next.length; i += 1) {
    const current = next[i];
    const leader = next
      .filter((candidate) => candidate.lane === current.lane && candidate.id !== current.id)
      .map((candidate) => ({ ...candidate, distance: candidate.z - current.z }))
      .filter((candidate) => candidate.distance > 0)
      .sort((a, b) => a.distance - b.distance)[0];
    let targetSpeed = config.cruiseSpeed + (current.id % 3) * 0.7;
    if (leader) {
      const safeGap = Math.max(config.minGap, current.speed * config.headwaySeconds);
      if (leader.distance < safeGap + 8) targetSpeed = Math.min(targetSpeed, leader.speed);
      if (leader.distance < safeGap) targetSpeed = Math.min(targetSpeed, Math.max(0, leader.speed - 1.5));
    }
    current.speed += Math.max(-3.5 * dt, Math.min(config.acceleration * dt, (targetSpeed - current.speed)));
    current.speed = Math.max(config.minSpeed, Math.min(config.maxSpeed, current.speed));
    current.z += current.speed * dt;
    if (current.z > config.worldEnd) current.z = config.worldStart - current.length;
  }
  return next;
}
