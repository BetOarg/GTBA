export function findVehicleAsset(manifest, vehicleId) {
  if (!Array.isArray(manifest?.assets)) return null;
  return manifest.assets.find((asset) => asset?.vehicleId === vehicleId) ?? null;
}

export function splitVehicleModelPath(modelPath) {
  if (typeof modelPath !== "string"
    || !modelPath.startsWith("/assets/vehicles/")
    || !modelPath.toLowerCase().endsWith(".glb")
    || modelPath.includes("..")
    || modelPath.includes("\\")) {
    throw new Error("La ruta del modelo debe ser un GLB local bajo /assets/vehicles/.");
  }

  const slash = modelPath.lastIndexOf("/");
  return {
    rootUrl: modelPath.slice(0, slash + 1),
    fileName: modelPath.slice(slash + 1),
  };
}

export async function attachVehicleAsset({
  asset,
  vehicleRoot,
  placeholderMeshes = [],
  importModel,
  createRoot,
}) {
  if (!asset || asset.status === "placeholder") return { status: "placeholder" };
  if (asset.status !== "ready") throw new Error("Estado de asset no reconocido.");
  if (typeof importModel !== "function" || typeof createRoot !== "function") {
    throw new Error("Faltan las funciones de importación o creación del nodo raíz.");
  }

  const { rootUrl, fileName } = splitVehicleModelPath(asset.modelPath);
  const imported = await importModel(rootUrl, fileName);
  if (!Array.isArray(imported?.rootNodes) || imported.rootNodes.length === 0) {
    throw new Error("El GLB no contiene nodos raíz importables.");
  }

  const modelRoot = createRoot();
  modelRoot.parent = vehicleRoot;
  modelRoot.scaling.setAll(asset.unitScale);
  modelRoot.rotation.y = asset.rotationY;
  for (const node of imported.rootNodes) node.parent = modelRoot;
  for (const mesh of placeholderMeshes) mesh.setEnabled(false);

  return { status: "ready", root: modelRoot };
}
