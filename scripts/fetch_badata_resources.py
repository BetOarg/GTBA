#!/usr/bin/env python3
"""Descarga reproducible de capas vectoriales desde la API pública de BA Data.

Solo usa la biblioteca estándar. No presupone URLs de archivos: las obtiene de
package_show y conserva metadatos, licencia declarada, URL, tamaño y SHA-256.
Ejecutar desde un clon local con conectividad a Internet.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

API = "https://data.buenosaires.gob.ar/api/3/action"
DEFAULT_DATASETS = ("juqdkmgo-30", "manzanas", "espacios-verdes")
PREFERRED = {".geojson", ".json", ".zip", ".shp", ".gpkg"}
FORMAT_SUFFIX = {
    "geojson": ".geojson",
    "json": ".json",
    "zip": ".zip",
    "shp": ".zip",
    "gpkg": ".gpkg",
}
USER_AGENT = "GTBA-open-data-fetcher/1.0 (reproducible research; public data)"


def request_bytes(url: str, timeout: int = 45) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as response:
        return response.read()


def package_metadata(dataset_id: str) -> dict:
    url = API + "/package_show?" + urllib.parse.urlencode({"id": dataset_id})
    payload = json.loads(request_bytes(url))
    if not payload.get("success"):
        raise RuntimeError(f"BA Data no devolvió success=true para {dataset_id}: {payload.get('error')}")
    return payload["result"]


def safe_name(value: str) -> str:
    value = re.sub(r"[^A-Za-z0-9._-]+", "_", value).strip("._")
    return value[:120] or "resource"


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def download(url: str, destination: Path, max_bytes: int) -> tuple[int, str]:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    digest = hashlib.sha256()
    total = 0
    temp = destination.with_suffix(destination.suffix + ".part")
    try:
        with urllib.request.urlopen(req, timeout=90) as response, temp.open("wb") as out:
            declared = response.headers.get("Content-Length")
            if declared and int(declared) > max_bytes:
                raise RuntimeError(f"archivo supera el límite configurado ({declared} bytes)")
            while True:
                chunk = response.read(1024 * 1024)
                if not chunk:
                    break
                total += len(chunk)
                if total > max_bytes:
                    raise RuntimeError(f"descarga detenida: supera {max_bytes} bytes")
                digest.update(chunk)
                out.write(chunk)
        temp.replace(destination)
        return total, digest.hexdigest()
    except Exception:
        temp.unlink(missing_ok=True)
        raise


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", action="append", dest="datasets",
                        help="ID/slug CKAN; puede repetirse. Por defecto: calles, manzanas y espacios verdes.")
    parser.add_argument("--output", type=Path, default=Path("GIS/WorkingData/BAData"))
    parser.add_argument("--max-mb", type=int, default=700,
                        help="límite por archivo para evitar descargas accidentales grandes (default: 700 MB)")
    parser.add_argument("--dry-run", action="store_true", help="consulta metadatos y lista recursos sin descargar")
    args = parser.parse_args()

    if args.max_mb < 1:
        parser.error("--max-mb debe ser positivo")
    datasets = args.datasets or list(DEFAULT_DATASETS)
    args.output.mkdir(parents=True, exist_ok=True)
    manifest = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "api": API,
        "tool": "scripts/fetch_badata_resources.py",
        "downloads": [],
        "errors": [],
    }

    for dataset_id in datasets:
        try:
            metadata = package_metadata(dataset_id)
            resources = metadata.get("resources", [])
            print(f"\nDATASET: {metadata.get('title', dataset_id)} | id={metadata.get('id')}")
            print(f"Licencia declarada: {metadata.get('license_title') or metadata.get('license_id') or 'NO INFORMADA'}")
            candidates = []
            for resource in resources:
                url = resource.get("url")
                fmt = (resource.get("format") or "").lower().strip()
                name = resource.get("name") or resource.get("id") or "resource"
                url_suffix = Path(urllib.parse.urlparse(url or "").path).suffix.lower()
                suffix = url_suffix if url_suffix in PREFERRED else FORMAT_SUFFIX.get(fmt, url_suffix)
                if url and (fmt in FORMAT_SUFFIX or suffix in PREFERRED):
                    candidates.append((resource, name, suffix))
            if not candidates:
                print("  Sin recursos vectoriales descargables detectados.")
            for resource, name, suffix in candidates:
                url = resource["url"]
                print(f"  - {name} | formato={resource.get('format')} | {url}")
                if args.dry_run:
                    continue
                filename = safe_name(name)
                if not Path(filename).suffix:
                    filename += suffix or ".download"
                destination = args.output / safe_name(dataset_id) / filename
                destination.parent.mkdir(parents=True, exist_ok=True)
                if destination.exists():
                    print(f"    OMITIDO: ya existe; no se sobrescribe: {destination}")
                    manifest["downloads"].append({
                        "dataset_id": dataset_id, "resource_id": resource.get("id"),
                        "path": str(destination), "status": "already_exists",
                        "existing_sha256": sha256_file(destination),
                    })
                    continue
                try:
                    size, digest = download(url, destination, args.max_mb * 1024 * 1024)
                    print(f"    OK: {size} bytes | SHA-256 {digest}")
                    manifest["downloads"].append({
                        "dataset_id": dataset_id,
                        "dataset_title": metadata.get("title"),
                        "resource_id": resource.get("id"),
                        "resource_name": name,
                        "format": resource.get("format"),
                        "url": url,
                        "license_title": metadata.get("license_title"),
                        "license_id": metadata.get("license_id"),
                        "last_modified": resource.get("last_modified"),
                        "path": str(destination),
                        "size_bytes": size,
                        "sha256": digest,
                        "status": "downloaded",
                    })
                except Exception as exc:
                    message = f"{dataset_id}/{name}: {type(exc).__name__}: {exc}"
                    print(f"    ERROR: {message}", file=sys.stderr)
                    manifest["errors"].append(message)
        except Exception as exc:
            message = f"{dataset_id}: {type(exc).__name__}: {exc}"
            print(f"ERROR: {message}", file=sys.stderr)
            manifest["errors"].append(message)
        time.sleep(0.4)

    manifest_path = args.output / "download-manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"\nManifiesto: {manifest_path}")
    if args.dry_run:
        print("DRY RUN: no se descargaron archivos.")
    print(f"Descargas nuevas: {sum(x.get('status') == 'downloaded' for x in manifest['downloads'])}")
    print(f"Errores: {len(manifest['errors'])}")
    return 1 if manifest["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
