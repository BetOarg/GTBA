import { existsSync, readFileSync } from "node:fs";
import { resolve } from "node:path";
import { fileURLToPath } from "node:url";

const root = resolve(fileURLToPath(new URL("..", import.meta.url)));
const manifestPath = resolve(root, "src/vehicle-asset-manifest.json");
const manifest = JSON.parse(readFileSync(manifestPath, "utf8"));
const errors = [];

if (manifest.schemaVersion !== 1) errors.push("schemaVersion debe ser 1.");
if (manifest.coordinateSystem !== "gltf-y-up") errors.push("coordinateSystem debe ser gltf-y-up.");
if (manifest.origin !== "rear-axle-center-ground-plane") {
  errors.push("origin debe ser rear-axle-center-ground-plane.");
}
if (!Array.isArray(manifest.assets) || manifest.assets.length === 0) {
  errors.push("assets debe contener al menos un registro.");
}

const ids = new Set();
for (const asset of manifest.assets ?? []) {
  if (!asset.vehicleId || ids.has(asset.vehicleId)) {
    errors.push(`vehicleId ausente o duplicado: ${asset.vehicleId ?? "(vacío)"}.`);
  }
  ids.add(asset.vehicleId);

  if (!["placeholder", "ready"].includes(asset.status)) {
    errors.push(`${asset.vehicleId}: status debe ser placeholder o ready.`);
  }
  if (!Number.isFinite(asset.unitScale) || asset.unitScale <= 0) {
    errors.push(`${asset.vehicleId}: unitScale debe ser un número positivo.`);
  }
  if (!Number.isFinite(asset.rotationY)) {
    errors.push(`${asset.vehicleId}: rotationY debe ser numérico.`);
  }

  if (asset.status === "placeholder" && asset.modelPath !== null) {
    errors.push(`${asset.vehicleId}: un placeholder no puede declarar modelPath.`);
  }
  if (asset.status === "ready") {
    const modelPath = asset.modelPath;
    if (typeof modelPath !== "string"
      || !modelPath.startsWith("/assets/vehicles/")
      || !modelPath.toLowerCase().endsWith(".glb")
      || modelPath.includes("..")
      || modelPath.includes("\\")) {
      errors.push(`${asset.vehicleId}: modelPath debe ser una ruta GLB local bajo /assets/vehicles/.`);
    } else {
      const diskPath = resolve(root, "public", modelPath.slice(1));
      if (!diskPath.startsWith(resolve(root, "public", "assets", "vehicles")) || !existsSync(diskPath)) {
        errors.push(`${asset.vehicleId}: no existe el archivo declarado: ${modelPath}.`);
      }
    }
  }
}

if (errors.length) {
  console.error(errors.map((error) => `- ${error}`).join("\n"));
  process.exitCode = 1;
} else {
  console.log(`OK: ${manifest.assets.length} configuración(es) de vehículo; ningún GLB inexistente declarado.`);
}
