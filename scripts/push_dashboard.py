"""Push a local JSON file to update the dashboard.

Usage:
    python scripts/push_dashboard.py <json_file>

WARNING: Can break the dashboard if JSON is malformed.
Reads credentials from .env in the project root.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fetch_dashboard import load_env

from arcgis.gis import GIS


def main():
    if len(sys.argv) < 2:
        print("Usage: python push_dashboard.py <json_file>", file=sys.stderr)
        sys.exit(1)

    json_path = Path(sys.argv[1])
    if not json_path.exists():
        print(f"Error: {json_path} not found.", file=sys.stderr)
        sys.exit(1)

    data = json.loads(json_path.read_text(encoding="utf-8"))
    env = load_env()

    gis = GIS(env["url"], env["username"], env["password"])
    item = gis.content.get(env["dashboard_id"])
    if item is None:
        print(f"Error: Item {env['dashboard_id']} not found.", file=sys.stderr)
        sys.exit(1)

    result = item.update(data=json.dumps(data))
    if result:
        print("Dashboard updated successfully.")
    else:
        print("Error: Update failed.", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
