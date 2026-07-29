"""Save a timestamped snapshot of the dashboard JSON.

Usage:
    python scripts/save_snapshot.py "description of changes"

Creates: snapshots/YYYY-MM-DD_HHMMSS_description.json
Prints the saved filename to stdout.
"""
import json
import re
import sys
from datetime import datetime
from pathlib import Path

# Reuse fetch logic
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fetch_dashboard import load_env, fetch_dashboard

from arcgis.gis import GIS


def slugify(text):
    text = text.lower().strip()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[\s_]+", "-", text)
    text = re.sub(r"-+", "-", text)
    return text[:60]


def main():
    if len(sys.argv) < 2:
        print("Usage: python save_snapshot.py \"description\"", file=sys.stderr)
        sys.exit(1)

    description = sys.argv[1]
    slug = slugify(description)
    timestamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    filename = f"{timestamp}_{slug}.json"

    project_root = Path(__file__).resolve().parent.parent
    snapshots_dir = project_root / "snapshots"
    snapshots_dir.mkdir(exist_ok=True)

    env = load_env()
    gis = GIS(env["url"], env["username"], env["password"])
    data = fetch_dashboard(gis, env["dashboard_id"])

    output_path = snapshots_dir / filename
    output_path.write_text(json.dumps(data, indent=2), encoding="utf-8")

    # Print just the filename for easy scripting
    print(str(output_path))


if __name__ == "__main__":
    main()
