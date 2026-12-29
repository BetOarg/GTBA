const DEFAULTS = Object.freeze({
  acceleration: 8.5,
  reverseAcceleration: 4.5,
  braking: 13,
  dragPerFrame: 0.985,
  handbrakeDragPerFrame: 0.91,
  steeringResponse: 7,
  steeringRate: 0.78,
  maxForwardSpeed: 28,
  maxReverseSpeed: -5.5,
  minimumSteeringSpeed: 0.15,
  fullSteeringSpeed: 5,
});

function clamp(value, min, max) {
  return Math.max(min, Math.min(max, value));
}

function approach(value, target, amount) {
  if (value < target) return Math.min(value + amount, target);
  return Math.max(value - amount, target);
}

export function createDrivingState({ x = 0, z = 0, yaw = 0 } = {}) {
  return { x, z, yaw, speed: 0, steering: 0 };
}

export function stepDrivingSimulation(state, controls, deltaSeconds, tuning = {}) {
  if (!Number.isFinite(deltaSeconds) || deltaSeconds < 0) {
    throw new RangeError("deltaSeconds debe ser un número finito no negativo.");
  }

  const config = { ...DEFAULTS, ...tuning };
  const dt = Math.min(deltaSeconds, 0.05);
  let speed = state.speed;

  if (controls.accelerate) {
    speed += config.acceleration * dt;
  }
  if (controls.brake) {
    speed = speed > 0
      ? approach(speed, 0, config.braking * dt)
      : speed - config.reverseAcceleration * dt;
  }

  if (!controls.accelerate && !controls.brake) {
    speed *= Math.pow(config.dragPerFrame, dt * 60);
  }
  if (controls.handbrake) {
    speed *= Math.pow(config.handbrakeDragPerFrame, dt * 60);
  }
  speed = clamp(speed, config.maxReverseSpeed, config.maxForwardSpeed);

  const steerInput = Number(Boolean(controls.right)) - Number(Boolean(controls.left));
  const steering = state.steering
    + (steerInput - state.steering) * Math.min(1, dt * config.steeringResponse);
  let yaw = state.yaw;
  if (Math.abs(speed) > config.minimumSteeringSpeed) {
    const speedFactor = Math.min(1, Math.abs(speed) / config.fullSteeringSpeed);
    yaw += steering * speedFactor * Math.sign(speed) * dt * config.steeringRate;
  }

  return {
    x: state.x + Math.sin(yaw) * speed * dt,
    z: state.z + Math.cos(yaw) * speed * dt,
    yaw,
    speed,
    steering,
  };
}
