"""Fetch dashboard JSON from ArcGIS Online.

Usage:
    python scripts/fetch_dashboard.py [output_file]

If output_file is provided, saves JSON there. Otherwise prints to stdout.
Reads credentials from .env in the project root.
"""
import json
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from arcgis.gis import GIS


def get_project_root():
    return Path(__file__).resolve().parent.parent


def load_env():
    env_path = get_project_root() / ".env"
    load_dotenv(env_path)
    return {
        "url": os.getenv("arcgis_url"),
        "username": os.getenv("arcgis_username"),
        "password": os.getenv("arcgis_password"),
        "dashboard_id": os.getenv("test_dashboard_id"),
    }


def fetch_dashboard(gis, item_id):
    item = gis.content.get(item_id)
    if item is None:
        print(f"Error: Item {item_id} not found.", file=sys.stderr)
        sys.exit(1)
    return item.get_data()


def main():
    env = load_env()
    gis = GIS(env["url"], env["username"], env["password"])
    data = fetch_dashboard(gis, env["dashboard_id"])
    json_str = json.dumps(data, indent=2)

    if len(sys.argv) > 1:
        output_path = Path(sys.argv[1])
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(json_str, encoding="utf-8")
        print(f"Saved to {output_path}", file=sys.stderr)
    else:
        print(json_str)


if __name__ == "__main__":
    main()
