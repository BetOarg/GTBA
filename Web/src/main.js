import {
  Color3,
  Color4,
  DirectionalLight,
  Engine,
  FollowCamera,
  FreeCamera,
  HemisphericLight,
  MeshBuilder,
  Scene,
  SceneLoader,
  StandardMaterial,
  TransformNode,
  Vector3,
} from "@babylonjs/core";
import "@babylonjs/loaders/glTF";
import vehicleManifest from "./vehicle-asset-manifest.json";
import { attachVehicleAsset, findVehicleAsset } from "./vehicle-assets.js";
import "./style.css";
import { createAdaptiveQuality } from "./adaptive-quality.js";
import { createDrivingState, stepDrivingSimulation } from "./driving-physics.js";

const canvas = document.querySelector("#renderCanvas");
const statusNode = document.querySelector("#status");
const speedNode = document.querySelector("#speed");
const cameraLabel = document.querySelector("#cameraLabel");
const errorNode = document.querySelector("#error");
const qualityNode = document.querySelector("#qualityLabel");

const engine = new Engine(canvas, true, {
  preserveDrawingBuffer: false,
  stencil: true,
  adaptToDeviceRatio: true,
});
const scene = new Scene(engine);
const adaptiveQuality = createAdaptiveQuality(engine, qualityNode);
scene.clearColor = new Color4(0.56, 0.69, 0.76, 1);

new HemisphericLight("skyLight", new Vector3(0, 1, 0), scene).intensity = 0.82;
const sun = new DirectionalLight("sun", new Vector3(-0.35, -1, 0.45), scene);
sun.position = new Vector3(25, 45, -20);
sun.intensity = 0.72;

function material(name, hex, roughness = 0.85) {
  const mat = new StandardMaterial(name, scene);
  mat.diffuseColor = Color3.FromHexString(hex);
  mat.specularColor = new Color3(0.12, 0.12, 0.12);
  mat.specularPower = Math.max(8, 64 * (1 - roughness));
  return mat;
}

const asphalt = material("asphalt", "#343a3e");
const concrete = material("concrete", "#8b9291");
const lanePaint = material("lanePaint", "#e8dfc5");
const buildingA = material("buildingA", "#b9b0a0");
const buildingB = material("buildingB", "#8d999b");
const placeholderPaint = material("temporaryVehicle", "#c47b35", 0.45);
const glass = material("placeholderGlass", "#344e59", 0.25);
const rubber = material("rubber", "#17191a");
const metal = material("metal", "#aeb4b5", 0.35);
const interior = material("interior", "#292d30");

const ground = MeshBuilder.CreateGround("ground", { width: 260, height: 260 }, scene);
ground.position.y = -0.08;
ground.material = concrete;
ground.freezeWorldMatrix();

const road = MeshBuilder.CreateGround("testRoad", { width: 22, height: 190 }, scene);
road.position.y = 0.005;
road.material = asphalt;
road.freezeWorldMatrix();

const grass = material("urbanGrass", "#65765a");
const treeBark = material("treeBark", "#66503d");
const foliage = material("foliage", "#54734d");
const lampMetal = material("streetLampMetal", "#697477", 0.5);
const lampGlow = material("streetLampGlow", "#e6d5a4", 0.3);

// Four-lane boulevard blockout with sidewalks and planted verges.
for (const side of [-1, 1]) {
  const sidewalk = MeshBuilder.CreateGround("sidewalk", { width: 6, height: 190 }, scene);
  sidewalk.position.set(side * 14, 0.015, 0);
  sidewalk.material = concrete;
  sidewalk.freezeWorldMatrix();

  const verge = MeshBuilder.CreateGround("plantedVerge", { width: 3.5, height: 190 }, scene);
  verge.position.set(side * 19, -0.005, 0);
  verge.material = grass;
  verge.freezeWorldMatrix();

  const curb = MeshBuilder.CreateBox("sidewalkCurb", { width: 0.22, height: 0.22, depth: 190 }, scene);
  curb.position.set(side * 11.15, 0.12, 0);
  curb.material = lanePaint;
  curb.freezeWorldMatrix();
}

// Dashed lane separators in addition to the central divider.
for (const x of [-3.6, 3.6]) {
  for (let z = -88; z <= 88; z += 12) {
    const dash = MeshBuilder.CreateBox("laneSeparator", { width: 0.12, height: 0.025, depth: 5 }, scene);
    dash.position.set(x, 0.035, z);
    dash.material = lanePaint;
    dash.freezeWorldMatrix();
  }
}

// Repeating street furniture gives the blockout a readable urban scale.
for (let z = -78; z <= 78; z += 26) {
  for (const side of [-1, 1]) {
    const pole = MeshBuilder.CreateCylinder("streetLampPole", { diameter: 0.12, height: 7.2, tessellation: 10 }, scene);
    pole.position.set(side * 10.4, 3.6, z);
    pole.material = lampMetal;
    pole.freezeWorldMatrix();

    const arm = MeshBuilder.CreateBox("streetLampArm", { width: 1.45, height: 0.10, depth: 0.10 }, scene);
    arm.position.set(side * 9.8, 7.05, z);
    arm.material = lampMetal;
    arm.freezeWorldMatrix();

    const fixture = MeshBuilder.CreateBox("streetLampFixture", { width: 0.62, height: 0.16, depth: 0.28 }, scene);
    fixture.position.set(side * 9.15, 6.98, z);
    fixture.material = lampGlow;
    fixture.freezeWorldMatrix();

    const trunk = MeshBuilder.CreateCylinder("streetTreeTrunk", { diameter: 0.34, height: 2.8, tessellation: 8 }, scene);
    trunk.position.set(side * 20.2, 1.4, z + 8);
    trunk.material = treeBark;
    trunk.freezeWorldMatrix();

    const crown = MeshBuilder.CreateSphere("streetTreeCrown", { diameter: 4.2, segments: 8 }, scene);
    crown.position.set(side * 20.2, 4.0, z + 8);
    crown.material = foliage;
    crown.freezeWorldMatrix();
  }
}

for (let z = -88; z <= 88; z += 12) {
  const dash = MeshBuilder.CreateBox("centerLine", { width: 0.16, height: 0.025, depth: 5 }, scene);
  dash.position.set(0, 0.035, z);
  dash.material = lanePaint;
  dash.freezeWorldMatrix();
}
for (const x of [-11, 11]) {
  const edge = MeshBuilder.CreateBox("roadEdge", { width: 0.18, height: 0.04, depth: 190 }, scene);
  edge.position.set(x, 0.025, 0);
  edge.material = lanePaint;
  edge.freezeWorldMatrix();
}

// Neutral blockout buildings provide scale only; they are not historical Buenos Aires assets.
for (let i = 0; i < 18; i += 1) {
  for (const side of [-1, 1]) {
    const width = 7 + (i % 3) * 2;
    const depth = 7 + (i % 4) * 1.5;
    const height = 9 + ((i * 7) % 22);
    const building = MeshBuilder.CreateBox("testBlock", { width, depth, height }, scene);
    building.position.set(side * (28 + (i % 2) * 3), height / 2 - 0.05, -82 + i * 9.5);
    building.material = i % 2 === 0 ? buildingA : buildingB;
    building.freezeWorldMatrix();
  }
}

const vehicle = new TransformNode("temporaryVehicleRoot", scene);
const placeholderVehicleMeshes = [];
const body = MeshBuilder.CreateBox("vehicleBody", { width: 1.9, height: 0.68, depth: 4.25 }, scene);
body.parent = vehicle;
body.position.y = 0.82;
body.material = placeholderPaint;
placeholderVehicleMeshes.push(body);

const cabin = MeshBuilder.CreateBox("vehicleCabin", { width: 1.55, height: 0.78, depth: 1.95 }, scene);
cabin.parent = vehicle;
cabin.position.set(0, 1.48, -0.28);
cabin.material = glass;
placeholderVehicleMeshes.push(cabin);

const hood = MeshBuilder.CreateBox("vehicleHood", { width: 1.82, height: 0.12, depth: 1.18 }, scene);
hood.parent = vehicle;
hood.position.set(0, 1.18, 1.28);
hood.material = placeholderPaint;
placeholderVehicleMeshes.push(hood);

const dashboard = MeshBuilder.CreateBox("temporaryDashboard", { width: 1.38, height: 0.13, depth: 0.34 }, scene);
dashboard.parent = vehicle;
dashboard.position.set(0, 1.17, 0.42);
dashboard.material = interior;
placeholderVehicleMeshes.push(dashboard);

for (const x of [-0.98, 0.98]) {
  for (const z of [-1.35, 1.35]) {
    const wheel = MeshBuilder.CreateCylinder("wheel", { diameter: 0.72, height: 0.24, tessellation: 20 }, scene);
    wheel.parent = vehicle;
    wheel.rotation.z = Math.PI / 2;
    wheel.position.set(x, 0.43, z);
    wheel.material = rubber;
    placeholderVehicleMeshes.push(wheel);
    const hub = MeshBuilder.CreateCylinder("hub", { diameter: 0.31, height: 0.255, tessellation: 16 }, scene);
    hub.parent = vehicle;
    hub.rotation.z = Math.PI / 2;
    hub.position.set(x * 1.01, 0.43, z);
    hub.material = metal;
    placeholderVehicleMeshes.push(hub);
  }
}

const cameras = [
  new FreeCamera("driverCamera", new Vector3(0, 1.45, 0.55), scene),
  new FreeCamera("cabinCamera", new Vector3(0, 1.72, -0.38), scene),
  new FollowCamera("closeFollowCamera", new Vector3(0, 4, -8), scene),
  new FollowCamera("farFollowCamera", new Vector3(0, 7, -14), scene),
  new FreeCamera("sideCamera", new Vector3(5, 2.7, -1), scene),
];
cameras[2].radius = 10;
cameras[2].heightOffset = 4.0;
cameras[2].rotationOffset = 180;
cameras[2].cameraAcceleration = 0.06;
cameras[2].maxCameraSpeed = 30;
cameras[3].radius = 16;
cameras[3].heightOffset = 6.5;
cameras[3].rotationOffset = 180;
cameras[3].cameraAcceleration = 0.05;
cameras[3].maxCameraSpeed = 35;
cameras[2].lockedTarget = body;
cameras[3].lockedTarget = body;
cameras.forEach((camera) => {
  camera.minZ = 0.08;
  camera.maxZ = 500;
  camera.fov = 0.82;
});

const cameraNames = ["Conductor", "Cabina", "Seguimiento cercano", "Seguimiento lejano", "Lateral"];
let activeCameraIndex = 0;
function setCamera(index) {
  activeCameraIndex = (index + cameras.length) % cameras.length;
  scene.activeCamera = cameras[activeCameraIndex];
  if (activeCameraIndex !== 2 && activeCameraIndex !== 3) {
    cameras[activeCameraIndex].setTarget(vehicle.position.add(new Vector3(0, 1.15, 8)));
  }
  document.querySelectorAll("[data-camera]").forEach((button) => {
    button.classList.toggle("selected", Number(button.dataset.camera) === activeCameraIndex);
  });
  cameraLabel.textContent = `Cámara ${activeCameraIndex + 1} · ${cameraNames[activeCameraIndex]}`;
}
document.querySelectorAll("[data-camera]").forEach((button) => {
  button.addEventListener("click", () => setCamera(Number(button.dataset.camera)));
});

const vehicleAsset = findVehicleAsset(vehicleManifest, "CAR-006");
async function loadVehicleModel() {
  if (!vehicleAsset || vehicleAsset.status !== "ready") {
    return { status: "placeholder" };
  }

  statusNode.textContent = "Cargando modelo 3D del vehículo…";
  try {
    const result = await attachVehicleAsset({
      asset: vehicleAsset,
      vehicleRoot: vehicle,
      placeholderMeshes: placeholderVehicleMeshes,
      importModel: (rootUrl, fileName) => SceneLoader.ImportMeshAsync(null, rootUrl, fileName, scene),
      createRoot: () => new TransformNode(`${vehicleAsset.vehicleId}_modelRoot`, scene),
    });
    statusNode.textContent = result.status === "ready"
      ? "Modelo 3D cargado · circuito de prueba"
      : "Vehículo temporal · modelo histórico pendiente";
    return result;
  } catch (error) {
    console.warn("No se pudo cargar el GLB del vehículo; se conserva el placeholder.", error);
    statusNode.textContent = "Modelo 3D no disponible · vehículo temporal";
    return { status: "placeholder", error };
  }
}

const input = { accelerate: false, brake: false, left: false, right: false, handbrake: false };
const keyMap = {
  KeyW: "accelerate", ArrowUp: "accelerate",
  KeyS: "brake", ArrowDown: "brake",
  KeyA: "left", ArrowLeft: "left",
  KeyD: "right", ArrowRight: "right",
  Space: "handbrake",
};
const pressedKeys = new Set();
const pointersByAction = new Map();

function refreshInput(action) {
  const heldByKeyboard = [...pressedKeys].some((code) => keyMap[code] === action);
  const heldByTouch = (pointersByAction.get(action)?.size ?? 0) > 0;
  input[action] = heldByKeyboard || heldByTouch;
}

function clearInputs() {
  pressedKeys.clear();
  pointersByAction.clear();
  Object.keys(input).forEach((action) => { input[action] = false; });
}

window.addEventListener("keydown", (event) => {
  const action = keyMap[event.code];
  if (action) {
    pressedKeys.add(event.code);
    refreshInput(action);
    event.preventDefault();
  }
  if (/^[1-5]$/.test(event.key)) setCamera(Number(event.key) - 1);
});
window.addEventListener("keyup", (event) => {
  const action = keyMap[event.code];
  if (action) {
    pressedKeys.delete(event.code);
    refreshInput(action);
    event.preventDefault();
  }
});
window.addEventListener("blur", clearInputs);

document.querySelectorAll("[data-control]").forEach((button) => {
  const action = button.dataset.control;
  function releasePointer(pointerId) {
    const pointers = pointersByAction.get(action);
    pointers?.delete(pointerId);
    if (pointers?.size === 0) pointersByAction.delete(action);
    refreshInput(action);
  }
  button.addEventListener("pointerdown", (event) => {
    event.preventDefault();
    const pointers = pointersByAction.get(action) ?? new Set();
    pointers.add(event.pointerId);
    pointersByAction.set(action, pointers);
    refreshInput(action);
    button.setPointerCapture?.(event.pointerId);
  });
  button.addEventListener("pointerup", (event) => releasePointer(event.pointerId));
  button.addEventListener("pointercancel", (event) => releasePointer(event.pointerId));
  button.addEventListener("lostpointercapture", (event) => releasePointer(event.pointerId));
});

let drivingState = createDrivingState();
const forward = new Vector3();
const right = new Vector3();
const up = new Vector3(0, 1, 0);
const cameraTarget = new Vector3();

function updateCamera() {
  const yaw = vehicle.rotation.y;
  forward.set(Math.sin(yaw), 0, Math.cos(yaw));
  right.set(Math.cos(yaw), 0, -Math.sin(yaw));
  if (activeCameraIndex === 0 || activeCameraIndex === 1) {
    const localHeight = activeCameraIndex === 0 ? 1.48 : 1.72;
    const localDepth = activeCameraIndex === 0 ? 0.55 : -0.38;
    cameras[activeCameraIndex].position.copyFrom(vehicle.position)
      .addInPlace(up.scale(localHeight))
      .addInPlace(forward.scale(localDepth));
    cameraTarget.copyFrom(vehicle.position).addInPlace(up.scale(localHeight - 0.08)).addInPlace(forward.scale(12));
    cameras[activeCameraIndex].setTarget(cameraTarget);
  } else if (activeCameraIndex === 4) {
    cameras[4].position.copyFrom(vehicle.position)
      .addInPlace(right.scale(5.2))
      .addInPlace(up.scale(2.1))
      .subtractInPlace(forward.scale(0.8));
    cameraTarget.copyFrom(vehicle.position).addInPlace(up.scale(1.05));
    cameras[4].setTarget(cameraTarget);
  }
}

scene.activeCamera = cameras[2];
statusNode.textContent = "Motor 3D listo · avenida urbana en blockout";
setCamera(2);

function renderFrame() {
  const dt = Math.min(engine.getDeltaTime() / 1000, 0.05);
  adaptiveQuality.update(dt);
  drivingState = stepDrivingSimulation(drivingState, input, dt);
  drivingState.x = Math.max(-7.3, Math.min(7.3, drivingState.x));
  drivingState.z = Math.max(-94, Math.min(94, drivingState.z));
  vehicle.position.set(drivingState.x, vehicle.position.y, drivingState.z);
  vehicle.rotation.y = drivingState.yaw;

  speedNode.textContent = String(Math.round(Math.abs(drivingState.speed) * 3.6));
  updateCamera();
  scene.render();
}

let renderLoopActive = false;
let userPaused = false;
const pauseToggle = document.querySelector("#pauseToggle");

function resumeGame() {
  if (renderLoopActive || document.hidden || userPaused) return;
  engine.resize();
  engine.runRenderLoop(renderFrame);
  renderLoopActive = true;
  statusNode.textContent = "Motor 3D listo · avenida urbana en blockout";
  pauseToggle.textContent = "Pausar";
}
function pauseGame(message = "En pausa · vuelve a la pestaña para continuar") {
  clearInputs();
  if (renderLoopActive) {
    engine.stopRenderLoop(renderFrame);
    renderLoopActive = false;
  }
  statusNode.textContent = message;
}

pauseToggle.addEventListener("click", () => {
  userPaused = !userPaused;
  if (userPaused) pauseGame("Pausa manual");
  else resumeGame();
  pauseToggle.textContent = userPaused ? "Continuar" : "Pausar";
});

document.addEventListener("visibilitychange", () => {
  if (document.hidden) pauseGame("Pestaña en segundo plano");
  else resumeGame();
});
window.addEventListener("pagehide", () => pauseGame("Sesión suspendida"));
window.addEventListener("pageshow", resumeGame);

canvas.addEventListener("webglcontextlost", (event) => {
  event.preventDefault();
  pauseGame();
  statusNode.textContent = "Gráficos suspendidos · recuperando WebGL…";
});
canvas.addEventListener("webglcontextrestored", () => {
  resumeGame();
});

resumeGame();
void loadVehicleModel();
window.addEventListener("resize", () => engine.resize());
setCamera(2);

window.addEventListener("error", (event) => {
  errorNode.hidden = false;
  errorNode.textContent = `Error de ejecución: ${event.message}`;
});
window.addEventListener("unhandledrejection", (event) => {
  errorNode.hidden = false;
  errorNode.textContent = `Error de recurso: ${String(event.reason)}`;
});
