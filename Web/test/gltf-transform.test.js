import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { mkdtemp, readFile, rm } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { spawnSync } from "node:child_process";
import { test } from "node:test";
import { Document, NodeIO } from "@gltf-transform/core";
import { ALL_EXTENSIONS } from "@gltf-transform/extensions";

const scriptPath = new URL("../scripts/optimize-glb.js", import.meta.url);

async function createFixture(path) {
  const document = new Document();
  document.createScene("Fixture").addChild(document.createNode("Root"));
  const io = new NodeIO().registerExtensions(ALL_EXTENSIONS);
  await io.write(path, document);
}

function hash(bytes) {
  return createHash("sha256").update(bytes).digest("hex");
}

test("GLB pipeline writes a separate derived file and preserves the source", async () => {
  const directory = await mkdtemp(join(tmpdir(), "gtba-gltf-"));
  const input = join(directory, "source.glb");
  const output = join(directory, "derived", "optimized.glb");
  try {
    await createFixture(input);
    const original = await readFile(input);
    const result = spawnSync(process.execPath, [scriptPath.pathname, input, output], {
      encoding: "utf8",
    });
    assert.equal(result.status, 0, result.stderr);
    assert.match(result.stdout, /Fuente intacta:/);
    assert.equal(hash(await readFile(input)), hash(original));
    const derived = await readFile(output);
    assert.equal(derived.toString("ascii", 0, 4), "glTF");
    assert.ok(derived.length > 0);
  } finally {
    await rm(directory, { recursive: true, force: true });
  }
});

test("GLB pipeline refuses to overwrite an existing output", async () => {
  const directory = await mkdtemp(join(tmpdir(), "gtba-gltf-"));
  const input = join(directory, "source.glb");
  const output = join(directory, "existing.glb");
  try {
    await createFixture(input);
    const sentinel = Buffer.from("do-not-overwrite");
    await (await import("node:fs/promises")).writeFile(output, sentinel);
    const result = spawnSync(process.execPath, [scriptPath.pathname, input, output], {
      encoding: "utf8",
    });
    assert.notEqual(result.status, 0);
    assert.match(result.stderr, /no se sobrescribe/i);
    assert.deepEqual(await readFile(output), sentinel);
  } finally {
    await rm(directory, { recursive: true, force: true });
  }
});

test("GLB pipeline rejects using the source as its own output", async () => {
  const directory = await mkdtemp(join(tmpdir(), "gtba-gltf-"));
  const input = join(directory, "source.glb");
  try {
    await createFixture(input);
    const original = await readFile(input);
    const result = spawnSync(process.execPath, [scriptPath.pathname, input, input], {
      encoding: "utf8",
    });
    assert.notEqual(result.status, 0);
    assert.match(result.stderr, /distinta del archivo fuente/i);
    assert.deepEqual(await readFile(input), original);
  } finally {
    await rm(directory, { recursive: true, force: true });
  }
});
