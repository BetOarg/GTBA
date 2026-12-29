import { existsSync } from "node:fs";
import { mkdir, readFile, stat, writeFile } from "node:fs/promises";
import { dirname, extname, resolve } from "node:path";
import { pathToFileURL } from "node:url";
import { NodeIO } from "@gltf-transform/core";
import { ALL_EXTENSIONS } from "@gltf-transform/extensions";
import { dedup, prune } from "@gltf-transform/functions";

export async function optimizeGlb(inputArg, outputArg) {
  if (!inputArg || !outputArg) {
    throw new Error("Uso: npm run optimize:glb -- <entrada.glb> <salida.glb>");
  }

  const inputPath = resolve(inputArg);
  const outputPath = resolve(outputArg);

  if (extname(inputPath).toLowerCase() !== ".glb"
    || extname(outputPath).toLowerCase() !== ".glb") {
    throw new Error("La entrada y la salida deben usar la extensión .glb.");
  }
  if (inputPath === outputPath) {
    throw new Error("La salida debe ser distinta del archivo fuente.");
  }
  if (!existsSync(inputPath)) {
    throw new Error(`No existe el GLB de entrada: ${inputPath}`);
  }
  if (existsSync(outputPath)) {
    throw new Error(`La salida ya existe; no se sobrescribe: ${outputPath}`);
  }

  const inputBytes = await readFile(inputPath);
  if (inputBytes.length < 20 || inputBytes.toString("ascii", 0, 4) !== "glTF") {
    throw new Error("El archivo de entrada no parece ser un GLB válido (magic glTF ausente).");
  }

  const io = new NodeIO().registerExtensions(ALL_EXTENSIONS);
  const document = await io.read(inputPath);
  await document.transform(
    dedup({ keepUniqueNames: true }),
    prune({ keepExtras: true }),
  );

  const outputBytes = await io.writeBinary(document);
  if (outputBytes.length < 20 || Buffer.from(outputBytes).toString("ascii", 0, 4) !== "glTF") {
    throw new Error("glTF Transform no produjo una salida GLB válida.");
  }

  await mkdir(dirname(outputPath), { recursive: true });
  // 'wx' is an exclusive create: a concurrent process cannot overwrite an existing file.
  await writeFile(outputPath, outputBytes, { flag: "wx" });

  const sourceSize = (await stat(inputPath)).size;
  const outputSize = (await stat(outputPath)).size;
  const delta = sourceSize - outputSize;
  const percent = sourceSize === 0 ? 0 : (delta / sourceSize) * 100;

  console.log(`Fuente intacta: ${inputPath}`);
  console.log(`Derivado:       ${outputPath}`);
  console.log(`Tamaño fuente:  ${sourceSize} bytes`);
  console.log(`Tamaño salida:  ${outputSize} bytes`);
  console.log(`Diferencia:     ${delta} bytes (${percent.toFixed(2)}%)`);
  if (delta <= 0) {
    console.log("Aviso: el derivado no es más pequeño; conservar ambos y evaluar antes de integrarlo.");
  }
  return { inputPath, outputPath, sourceSize, outputSize, delta, percent };
}

const isDirectExecution = process.argv[1]
  && import.meta.url === pathToFileURL(resolve(process.argv[1])).href;

if (isDirectExecution) {
  optimizeGlb(process.argv[2], process.argv[3]).catch((error) => {
    console.error(`Error: ${error.message}`);
    process.exitCode = 1;
  });
}
