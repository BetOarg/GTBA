#!/usr/bin/env python3
"""Descarga selectiva y auditable de recursos GIS oficiales de BA Data."""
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
CDN_BASE = "https://cdn.buenosaires.gob.ar/datosabiertos/"
DEFAULT_RESOURCES = {
    "juqdkmgo-30": {"2941f731-0a2e-4391-b8c9-a2912a80c081"},  # Callejero GeoJSON
    "juqdkmgo-138": {"78a97854-6930-4d1c-b345-deb43168d88d"},  # Manzanas GeoJSON
    "juqdkmgo-96": {"2a9af960-02a3-44bb-b57e-0a8295f6e0e2"},  # Espacios verdes públicos GeoJSON
    "barrios": {"1c3d185b-fdc9-474b-b41b-9bd960a3806e"},  # Barrios oficiales GeoJSON
}
FORMAT_SUFFIX = {
    "geojson": ".geojson", "json": ".json", "zip": ".zip",
    "shp": ".zip", "gpkg": ".gpkg",
}
ALLOWED_SUFFIXES = {".geojson", ".json", ".zip", ".gpkg"}
USER_AGENT = "GTBA-open-data-fetcher/1.2 (reproducible public-data research)"


def request_bytes(url: str, timeout: int = 45) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as response:
        return response.read()


def package_metadata(dataset_id: str) -> dict:
    url = API + "/package_show?" + urllib.parse.urlencode({"id": dataset_id})
    payload = json.loads(request_bytes(url))
    if not payload.get("success"):
        raise RuntimeError(f"CKAN package_show falló para {dataset_id}: {payload.get('error')}")
    return payload["result"]


def safe_name(value: str) -> str:
    value = re.sub(r"[^A-Za-z0-9._-]+", "_", value).strip("._")
    return value[:120] or "resource"


def normalize_resource_url(url: str) -> str:
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme in {"http", "https"}:
        return url
    if url.startswith("/datasets/"):
        return urllib.parse.urljoin(CDN_BASE, url.lstrip("/"))
    return urllib.parse.urljoin(CDN_BASE, url)


def resource_suffix(resource: dict) -> str | None:
    fmt = (resource.get("format") or "").lower().strip()
    filename = resource.get("fileName") or ""
    url = resource.get("url") or ""
    candidates = [
        Path(urllib.parse.urlparse(url).path).suffix.lower(),
        Path(filename).suffix.lower(),
        FORMAT_SUFFIX.get(fmt, ""),
    ]
    return next((suffix for suffix in candidates if suffix in ALLOWED_SUFFIXES), None)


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
                raise RuntimeError(f"archivo supera el límite ({declared} bytes)")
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
                        help="ID o slug CKAN adicional; puede repetirse")
    parser.add_argument("--all-resources", action="store_true",
                        help="descargar todos los recursos vectoriales de los datasets indicados")
    parser.add_argument("--output", type=Path, default=Path("GIS/WorkingData/BAData"))
    parser.add_argument("--max-mb", type=int, default=700)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    if args.max_mb < 1:
        parser.error("--max-mb debe ser positivo")

    datasets = args.datasets or list(DEFAULT_RESOURCES)
    manifest = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "api": API,
        "tool_version": "1.2",
        "downloads": [],
        "errors": [],
    }
    args.output.mkdir(parents=True, exist_ok=True)

    for dataset_id in datasets:
        try:
            metadata = package_metadata(dataset_id)
            resources = metadata.get("resources", [])
            wanted = None if args.all_resources else DEFAULT_RESOURCES.get(dataset_id)
            if wanted is None and not args.all_resources and args.datasets:
                print(f"AVISO: {dataset_id} no tiene selección predeterminada; use --all-resources para incluir todos.")
                continue
            found_ids = set()
            print(f"\nDATASET: {metadata.get('title', dataset_id)} [{metadata.get('id')}]")
            for resource in resources:
                resource_id = resource.get("id")
                if wanted is not None and resource_id not in wanted:
                    continue
                if wanted is not None:
                    found_ids.add(resource_id)
                url = resource.get("url")
                suffix = resource_suffix(resource)
                if not url or suffix is None:
                    if wanted is None:
                        continue
                    message = f"{dataset_id}/{resource_id}: recurso seleccionado sin URL o formato vectorial admitido."
                    manifest["errors"].append(message)
                    print(f"  ERROR: {message}", file=sys.stderr)
                    continue
                url = normalize_resource_url(url)
                name = resource.get("name") or resource_id or "resource"
                filename = safe_name(resource.get("fileName") or name)
                if Path(filename).suffix.lower() not in ALLOWED_SUFFIXES:
                    filename += suffix
                destination = args.output / safe_name(dataset_id) / filename
                print(f"  {name} | {suffix} | {url}")
                if args.dry_run:
                    continue
                destination.parent.mkdir(parents=True, exist_ok=True)
                if destination.exists():
                    entry = {
                        "dataset_id": metadata.get("id"),
                        "dataset_title": metadata.get("title"),
                        "resource_id": resource_id,
                        "resource_name": name,
                        "path": str(destination),
                        "size_bytes": destination.stat().st_size,
                        "sha256": sha256_file(destination),
                        "status": "already_exists",
                    }
                else:
                    try:
                        size, digest = download(url, destination, args.max_mb * 1024 * 1024)
                        entry = {
                            "dataset_id": metadata.get("id"),
                            "dataset_title": metadata.get("title"),
                            "resource_id": resource_id,
                            "resource_name": name,
                            "format": resource.get("format"),
                            "url": url,
                            "dataset_license_id": metadata.get("license_id"),
                            "dataset_license_title": metadata.get("license_title"),
                            "resource_license_id": resource.get("license_id"),
                            "resource_license_title": resource.get("license_title"),
                            "last_modified": resource.get("last_modified"),
                            "path": str(destination),
                            "size_bytes": size,
                            "sha256": digest,
                            "status": "downloaded",
                        }
                    except Exception as exc:
                        message = f"{dataset_id}/{resource_id}: {type(exc).__name__}: {exc}"
                        print(f"  ERROR: {message}", file=sys.stderr)
                        manifest["errors"].append(message)
                        continue
                manifest["downloads"].append(entry)
                print(f"  {entry['status']}: {entry['size_bytes']} bytes SHA-256={entry['sha256']}")
            if wanted:
                missing = wanted - found_ids
                if missing:
                    message = f"{dataset_id}: no se encontraron resource IDs seleccionados: {sorted(missing)}"
                    manifest["errors"].append(message)
                    print(f"  ERROR: {message}", file=sys.stderr)
        except Exception as exc:
            message = f"{dataset_id}: {type(exc).__name__}: {exc}"
            print(f"ERROR: {message}", file=sys.stderr)
            manifest["errors"].append(message)
        time.sleep(0.3)

    manifest_path = args.output / "download-manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"\nManifiesto: {manifest_path}")
    if args.dry_run:
        print("DRY RUN: no se descargó ningún archivo.")
    print(f"Recursos registrados: {len(manifest['downloads'])}; errores: {len(manifest['errors'])}")
    return 1 if manifest["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
