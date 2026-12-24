from __future__ import annotations

import json
import math
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "Data" / "Schemas" / "lane-network.schema.json"
EXAMPLE_PATH = ROOT / "Data" / "Examples" / "lane-network-synthetic.json"
ENDPOINT_TOLERANCE_M = 0.01


def validate_network(network: dict) -> list[str]:
    errors: list[str] = []
    nodes = network.get("nodes", [])
    lanes = network.get("lanes", [])
    connections = network.get("connections", [])
    signals = network.get("signals", [])
    stops = network.get("stops", [])

    def unique_ids(items: list[dict], label: str) -> set[str]:
        values = [item.get("id") for item in items]
        duplicates = sorted({value for value in values if values.count(value) > 1})
        if duplicates:
            errors.append(f"duplicate {label} IDs: {duplicates}")
        return {value for value in values if isinstance(value, str)}

    node_ids = unique_ids(nodes, "node")
    lane_ids = unique_ids(lanes, "lane")
    unique_ids(connections, "connection")
    unique_ids(signals, "signal")
    unique_ids(stops, "stop")

    node_by_id = {node["id"]: node for node in nodes if isinstance(node.get("id"), str)}
    lane_by_id = {lane["id"]: lane for lane in lanes if isinstance(lane.get("id"), str)}

    for lane in lanes:
        lane_id = lane.get("id", "<unknown>")
        start_id, end_id = lane.get("from_node"), lane.get("to_node")
        if start_id not in node_ids:
            errors.append(f"lane {lane_id}: unknown from_node {start_id!r}")
        if end_id not in node_ids:
            errors.append(f"lane {lane_id}: unknown to_node {end_id!r}")
        points = lane.get("points_m", [])
        if len(points) >= 2:
            if start_id in node_by_id and not _same_point(points[0], node_by_id[start_id]["position_m"]):
                errors.append(f"lane {lane_id}: first point does not match from_node")
            if end_id in node_by_id and not _same_point(points[-1], node_by_id[end_id]["position_m"]):
                errors.append(f"lane {lane_id}: last point does not match to_node")

    for connection in connections:
        source_id, target_id = connection.get("from_lane"), connection.get("to_lane")
        source, target = lane_by_id.get(source_id), lane_by_id.get(target_id)
        if source is None:
            errors.append(f"connection {connection.get('id')}: unknown from_lane {source_id!r}")
        if target is None:
            errors.append(f"connection {connection.get('id')}: unknown to_lane {target_id!r}")
        if source and target and source.get("to_node") != target.get("from_node"):
            errors.append(f"connection {connection.get('id')}: lanes do not meet at a common node")

    for signal in signals:
        node_id = signal.get("node_id")
        if node_id not in node_ids:
            errors.append(f"signal {signal.get('id')}: unknown node {node_id!r}")
        for lane_id in signal.get("controlled_incoming_lanes", []):
            lane = lane_by_id.get(lane_id)
            if lane is None:
                errors.append(f"signal {signal.get('id')}: unknown controlled lane {lane_id!r}")
            elif lane.get("to_node") != node_id:
                errors.append(f"signal {signal.get('id')}: controlled lane {lane_id!r} does not enter its node")

    for stop in stops:
        lane_id = stop.get("lane_id")
        if lane_id not in lane_ids:
            errors.append(f"stop {stop.get('id')}: unknown lane {lane_id!r}")

    return errors


def _same_point(first: list[float], second: list[float]) -> bool:
    return math.dist(first, second) <= ENDPOINT_TOLERANCE_M


def main() -> int:
    try:
        schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        network = json.loads(EXAMPLE_PATH.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"ROJO: cannot load lane network schema/example: {exc}")
        return 1

    schema_errors = list(Draft202012Validator(schema).iter_errors(network))
    semantic_errors = validate_network(network)
    if schema_errors or semantic_errors:
        print("ROJO: lane network validation failed:")
        for error in schema_errors:
            location = ".".join(str(part) for part in error.absolute_path) or "<root>"
            print(f" - schema [{location}]: {error.message}")
        for error in semantic_errors:
            print(f" - {error}")
        return 1

    print("VERDE: lane graph references, continuity, signal controls and stops validated.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
