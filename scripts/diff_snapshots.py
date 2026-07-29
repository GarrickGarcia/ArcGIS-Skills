"""Compare two dashboard JSON snapshots using DeepDiff.

Usage:
    python scripts/diff_snapshots.py <old.json> <new.json> [--full]

Outputs a structured diff focused on widgets and settings by default.
Use --full to see the complete diff.
"""
import json
import sys
from pathlib import Path

from deepdiff import DeepDiff


def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def format_diff(diff):
    """Format DeepDiff output into readable sections."""
    sections = []

    if "dictionary_item_added" in diff:
        sections.append("=== ADDED ===")
        for key in diff["dictionary_item_added"]:
            val = diff["dictionary_item_added"][key]
            # Truncate large values for readability
            val_str = json.dumps(val, indent=2)
            if len(val_str) > 500:
                val_str = val_str[:500] + "\n  ... (truncated)"
            sections.append(f"  {key}:\n    {val_str}")

    if "dictionary_item_removed" in diff:
        sections.append("\n=== REMOVED ===")
        for key in diff["dictionary_item_removed"]:
            sections.append(f"  {key}")

    if "values_changed" in diff:
        sections.append("\n=== CHANGED ===")
        for key, change in diff["values_changed"].items():
            old = json.dumps(change["old_value"])
            new = json.dumps(change["new_value"])
            if len(old) > 200:
                old = old[:200] + "..."
            if len(new) > 200:
                new = new[:200] + "..."
            sections.append(f"  {key}:")
            sections.append(f"    old: {old}")
            sections.append(f"    new: {new}")

    if "iterable_item_added" in diff:
        sections.append("\n=== ITEMS ADDED (arrays) ===")
        for key in diff["iterable_item_added"]:
            val = diff["iterable_item_added"][key]
            val_str = json.dumps(val, indent=2)
            if len(val_str) > 500:
                val_str = val_str[:500] + "\n  ... (truncated)"
            sections.append(f"  {key}:\n    {val_str}")

    if "iterable_item_removed" in diff:
        sections.append("\n=== ITEMS REMOVED (arrays) ===")
        for key in diff["iterable_item_removed"]:
            sections.append(f"  {key}")

    if "type_changes" in diff:
        sections.append("\n=== TYPE CHANGES ===")
        for key, change in diff["type_changes"].items():
            sections.append(f"  {key}: {change['old_type'].__name__} -> {change['new_type'].__name__}")

    if not sections:
        sections.append("No differences found.")

    return "\n".join(sections)


def main():
    if len(sys.argv) < 3:
        print("Usage: python diff_snapshots.py <old.json> <new.json> [--full]", file=sys.stderr)
        sys.exit(1)

    old_path = sys.argv[1]
    new_path = sys.argv[2]
    full_mode = "--full" in sys.argv

    old_data = load_json(old_path)
    new_data = load_json(new_path)

    if not full_mode:
        # Focus on desktopView contents (widgets, settings, header, layout)
        old_dv = old_data.get("desktopView", {})
        new_dv = new_data.get("desktopView", {})
        old_filtered = {
            "widgets": old_dv.get("widgets", []),
            "settings": old_dv.get("settings", {}),
            "header": old_dv.get("header", {}),
            "layout": old_dv.get("layout", {}),
        }
        new_filtered = {
            "widgets": new_dv.get("widgets", []),
            "settings": new_dv.get("settings", {}),
            "header": new_dv.get("header", {}),
            "layout": new_dv.get("layout", {}),
        }
        diff = DeepDiff(old_filtered, new_filtered, verbose_level=2)
    else:
        diff = DeepDiff(old_data, new_data, verbose_level=2)

    print(f"Comparing:\n  OLD: {old_path}\n  NEW: {new_path}\n")
    print(format_diff(diff))

    # Also output raw widget count for quick sanity check
    old_count = len(old_data.get("desktopView", {}).get("widgets", []))
    new_count = len(new_data.get("desktopView", {}).get("widgets", []))
    if old_count != new_count:
        print(f"\nWidget count: {old_count} -> {new_count} ({new_count - old_count:+d})")


if __name__ == "__main__":
    main()
