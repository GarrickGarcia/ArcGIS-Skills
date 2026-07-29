# Map Legend

**Widget type:** `legendWidget`

Displays the legend for a referenced map widget, showing symbology for all visible layers in that map. This is one of the simplest widget types -- it has no datasets and no direct data binding. Instead, it cross-references another widget via `mapWidgetId`.

---

## Minimal JSON

Captured from snapshot `2026-02-05_174232_map-legend-skeleton.json` (item `76d584ab867347e7bfb7b74e68936db3`).

```json
{
  "id": "6e0b56a6-c835-45f7-b46f-839b79bc67f6",
  "name": "Map legend (1)",
  "showLastUpdate": false,
  "noDataState": {
    "verticalAlignment": "middle",
    "showTopCaption": true,
    "showBottomCaption": true
  },
  "noFilterState": {
    "verticalAlignment": "middle",
    "showTopCaption": true,
    "showBottomCaption": true
  },
  "type": "legendWidget",
  "mapWidgetId": "2f8ba8a9-33d8-4c3e-b129-6eabe10e2ac1"
}
```

---

## Properties Reference

### Top-Level Properties

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string (UUID) | Yes | Unique identifier for the widget. Must be unique across the entire dashboard. |
| `name` | string | Yes | Display name shown in the element list. |
| `type` | string | Yes | Must be `"legendWidget"`. |
| `mapWidgetId` | string (UUID) | Yes | The `id` of a `mapWidget` in the same dashboard. This creates a cross-reference -- the legend renders symbology from this map. |
| `showLastUpdate` | boolean | No | Whether to show the timestamp of the last data refresh. Default `false`. |
| `noDataState` | object | No | Display settings when no data is available. See [State Objects](#state-objects). |
| `noFilterState` | object | No | Display settings when no filter is applied. See [State Objects](#state-objects). |

### State Objects

`noDataState` and `noFilterState` share this structure:

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `verticalAlignment` | string | No | Vertical alignment of content. Known values: `"middle"`, `"top"`, `"bottom"`. |
| `showTopCaption` | boolean | No | Whether to show the top caption in this state. |
| `showBottomCaption` | boolean | No | Whether to show the bottom caption in this state. |

---

## Data Binding

**This widget has no `datasets` array.** Instead of connecting to a feature layer or data source directly, the legend widget references a map widget by its `id` through the `mapWidgetId` property. The legend automatically reads symbology from all visible layers in the referenced map.

This is the only widget type that binds to another widget rather than to a data source.

---

## Substitution Points

When reusing this JSON as a template, replace these values:

| Property Path | What to Change | Notes |
|---------------|----------------|-------|
| `id` | Generate a new UUID v4 | Must be unique across the entire dashboard |
| `name` | Set a descriptive name | Shown in the element list |
| `mapWidgetId` | Set to the `id` of the target map widget | Must match an existing `mapWidget` in the same dashboard |

---

## Gotchas

1. **`mapWidgetId` must stay in sync with the map widget's `id`.** If you change the map widget's `id` (e.g., when cloning a template), you must also update `mapWidgetId` on every legend that references it. A stale reference will produce an empty legend with no error.

2. **No datasets.** Like the rich text widget, the legend widget has no `datasets` array. Do not add one. All data comes indirectly through the referenced map widget.

3. **Shows "No legend" if map layers lack symbology.** If the referenced map's layers do not have symbology configured (e.g., a basemap-only web map or layers using default single-symbol rendering without a legend definition), the legend panel will appear empty or display a "No legend" message.

4. **State objects are present but largely irrelevant.** The `noDataState` and `noFilterState` objects exist (as on all widgets) but have little practical effect since the legend itself has no direct data query. Include them for schema consistency.

5. **Cross-widget reference is unique.** The `mapWidgetId` pattern (referencing another widget by ID) is specific to the legend widget. No other widget type uses this binding approach. Keep this in mind when building template substitution logic -- legend widgets need a second-pass substitution to wire up the map reference after both widgets have their final IDs.
