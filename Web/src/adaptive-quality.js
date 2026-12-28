const PROFILES = [
  { name: "Bajo", scale: 1.75 },
  { name: "Medio", scale: 1.25 },
  { name: "Alto", scale: 1.0 },
];

function estimateInitialProfile() {
  const memory = Number(navigator.deviceMemory || 0);
  const cores = Number(navigator.hardwareConcurrency || 0);
  const compact = matchMedia("(pointer: coarse)").matches || Math.min(innerWidth, innerHeight) < 700;

  if ((memory && memory <= 4) || (cores && cores <= 4)) return 0;
  if (compact || (memory && memory <= 6) || (cores && cores <= 6)) return 1;
  return 2;
}

export function createAdaptiveQuality(engine, labelNode) {
  let profileIndex = estimateInitialProfile();
  let elapsed = 0;
  let lowSamples = 0;
  let highSamples = 0;

  function applyProfile() {
    const profile = PROFILES[profileIndex];
    engine.setHardwareScalingLevel(profile.scale);
    labelNode.textContent = `Calidad ${profile.name} · adaptativa`;
    labelNode.dataset.profile = profile.name.toLowerCase();
  }

  function update(deltaSeconds) {
    elapsed += deltaSeconds;
    if (elapsed < 2.5) return;
    elapsed = 0;

    const fps = engine.getFps();
    if (!Number.isFinite(fps) || fps <= 0) return;

    if (fps < 43) {
      lowSamples += 1;
      highSamples = 0;
    } else if (fps > 57) {
      highSamples += 1;
      lowSamples = 0;
    } else {
      lowSamples = 0;
      highSamples = 0;
    }

    if (lowSamples >= 2 && profileIndex < PROFILES.length - 1) {
      profileIndex += 1;
      lowSamples = 0;
      highSamples = 0;
      applyProfile();
    } else if (highSamples >= 6 && profileIndex > 0) {
      profileIndex -= 1;
      lowSamples = 0;
      highSamples = 0;
      applyProfile();
    }
  }

  applyProfile();
  return { update };
}
