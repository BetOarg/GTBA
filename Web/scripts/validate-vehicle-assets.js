import { existsSync, readFileSync } from "node:fs";
import { resolve, sep } from "node:path";
import { fileURLToPath } from "node:url";

export function validateVehicleManifest(manifest, publicRoot) {
  const errors = [];
  if (manifest?.schemaVersion !== 1) errors.push("schemaVersion debe ser 1.");
  if (manifest?.coordinateSystem !== "gltf-y-up") errors.push("coordinateSystem debe ser gltf-y-up.");
  if (manifest?.origin !== "rear-axle-center-ground-plane") {
    errors.push("origin debe ser rear-axle-center-ground-plane.");
  }
  if (!Array.isArray(manifest?.assets) || manifest.assets.length === 0) {
    errors.push("assets debe contener al menos un registro.");
    return errors;
  }

  const ids = new Set();
  const vehiclesRoot = resolve(publicRoot, "assets", "vehicles");
  for (const asset of manifest.assets) {
    if (!asset?.vehicleId || ids.has(asset.vehicleId)) {
      errors.push(`vehicleId ausente o duplicado: ${asset?.vehicleId ?? "(vacío)"}.`);
    }
    if (asset?.vehicleId) ids.add(asset.vehicleId);
    if (!["placeholder", "ready"].includes(asset?.status)) {
      errors.push(`${asset?.vehicleId ?? "vehículo"}: status debe ser placeholder o ready.`);
    }
    if (!Number.isFinite(asset?.unitScale) || asset.unitScale <= 0) {
      errors.push(`${asset?.vehicleId ?? "vehículo"}: unitScale debe ser un número positivo.`);
    }
    if (!Number.isFinite(asset?.rotationY)) {
      errors.push(`${asset?.vehicleId ?? "vehículo"}: rotationY debe ser numérico.`);
    }
    if (asset?.status === "placeholder" && asset.modelPath !== null) {
      errors.push(`${asset.vehicleId}: un placeholder no puede declarar modelPath.`);
    }
    if (asset?.status === "ready") {
      const modelPath = asset.modelPath;
      if (typeof modelPath !== "string"
        || !modelPath.startsWith("/assets/vehicles/")
        || !modelPath.toLowerCase().endsWith(".glb")
        || modelPath.includes("..")
        || modelPath.includes("\\\\")) {
        errors.push(`${asset.vehicleId}: modelPath debe ser una ruta GLB local bajo /assets/vehicles/.`);
      } else {
        const diskPath = resolve(publicRoot, modelPath.slice(1));
        if (!diskPath.startsWith(`${vehiclesRoot}${sep}`) || !existsSync(diskPath)) {
          errors.push(`${asset.vehicleId}: no existe el archivo declarado: ${modelPath}.`);
        }
      }
    }
  }
  return errors;
}

const root = resolve(fileURLToPath(new URL("..", import.meta.url)));
const manifestPath = resolve(root, "src/vehicle-asset-manifest.json");
const manifest = JSON.parse(readFileSync(manifestPath, "utf8"));
const errors = validateVehicleManifest(manifest, resolve(root, "public"));

if (errors.length) {
  console.error(errors.map((error) => `- ${error}`).join("\\n"));
  process.exitCode = 1;
} else {
  console.log(`OK: ${manifest.assets.length} configuración(es) de vehículo; ningún GLB inexistente declarado.`);
}
