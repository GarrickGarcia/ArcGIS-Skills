# Details

**Widget type:** `detailsWidget`

Displays detailed information about a single selected feature, typically driven by a selection action from another widget (list, table, map click, etc.). Shows the feature's popup-style content including title, field values, media, and attachments. Without an incoming selection, the widget displays its no-data state.

---

## Minimal JSON

Captured from baseline dashboard snapshot (item `76d584ab867347e7bfb7b74e68936db3`).

```json
{
  "id": "ea6cea16-fff3-4a89-942d-0f4a6f7463f1",
  "name": "Details (1)",
  "title": "{field/Location} - {field/CoverCond}",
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
  "datasets": [
    {
      "type": "serviceDataset",
      "name": "main",
      "dataSource": {
        "type": "layerDataSource",
        "itemId": "f0e4b479564145d0a68128efbac3051d",
        "layerId": "19b8eed9f02-layer-25"
      },
      "groupByFields": [],
      "orderByFields": [],
      "statisticDefinitions": [],
      "maxFeatures": 50,
      "outFields": ["*"],
      "returnDistinctValues": false,
      "allowSourceDownload": false,
      "allowSummaryDownload": false
    }
  ],
  "type": "detailsWidget",
  "showTitle": true,
  "showContents": true,
  "showMedia": true,
  "showAttachments": true
}
```

---

## Properties Reference

### Top-Level Properties

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string (UUID) | Yes | Unique identifier for the widget. Must be unique across the entire dashboard. |
| `name` | string | Yes | Display name shown in the element list and used for actions/selectors. |
| `type` | string | Yes | Must be `"detailsWidget"`. |
| `title` | string | No | Title text displayed at the top of the details panel. Supports `{field/FieldName}` tokens that resolve to the selected feature's attribute values. |
| `showLastUpdate` | boolean | No | Whether to show the timestamp of the last data refresh. Default `false`. |
| `showTitle` | boolean | No | Whether to display the title section. Default `true`. |
| `showContents` | boolean | No | Whether to display the feature's field/attribute content. Default `true`. |
| `showMedia` | boolean | No | Whether to display any media configured in the popup (charts, images). Default `true`. |
| `showAttachments` | boolean | No | Whether to display file attachments associated with the feature. Default `true`. |
| `datasets` | array | Yes | Array of dataset objects that supply data to the widget. See [Data Binding Patterns](#data-binding-patterns). |
| `noDataState` | object | No | Display settings when no feature is selected or dataset returns no data. See [State Objects](#state-objects). |
| `noFilterState` | object | No | Display settings when no filter is applied (if the widget requires a filter). |

### Title Token Syntax

The `title` property uses `{field/FieldName}` tokens to display attribute values from the selected feature:

```
"{field/Location} - {field/CoverCond}"
```

This resolves to something like `"Main St & 5th Ave - Good"` when a feature is selected. Multiple tokens can be combined with literal text. The token format is `{field/ExactFieldName}` where `ExactFieldName` must match the field name in the feature layer exactly (case-sensitive).

### State Objects

`noDataState` and `noFilterState` share this structure:

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `verticalAlignment` | string | No | Vertical alignment of content. Known values: `"middle"`, `"top"`, `"bottom"`. |
| `showTopCaption` | boolean | No | Whether to show the top section text in this state. |
| `showBottomCaption` | boolean | No | Whether to show the bottom section text in this state. |

---

## Data Binding Patterns

### datasets Array

The details widget expects exactly one dataset in the `datasets` array. Unlike the indicator widget, details does **not** use `statisticDefinitions` -- it works with individual feature records, not aggregations.

```json
"datasets": [
  {
    "type": "serviceDataset",
    "name": "main",
    "dataSource": { ... },
    "statisticDefinitions": [],
    "maxFeatures": 50,
    ...
  }
]
```

### serviceDataset

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"serviceDataset"`. |
| `name` | string | Yes | Must be `"main"` for the primary dataset of a details widget. |
| `dataSource` | object | Yes | Identifies the data source. See [layerDataSource](#layerdatasource). |
| `groupByFields` | array | No | Fields to group by. Always empty `[]` for details widgets. |
| `orderByFields` | array | No | Fields to order by. Always empty `[]` for details widgets. |
| `statisticDefinitions` | array | No | Always empty `[]` for details widgets (no aggregation). |
| `maxFeatures` | number | No | Maximum number of features to retrieve. Default appears to be `50`. |
| `outFields` | array | No | Fields to return. `["*"]` returns all fields. |
| `returnDistinctValues` | boolean | No | Whether to return only distinct values. Default `false`. |
| `allowSourceDownload` | boolean | No | Whether source data download is allowed. Default `false`. |
| `allowSummaryDownload` | boolean | No | Whether summary data download is allowed. Default `false`. |

### layerDataSource

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"layerDataSource"`. |
| `itemId` | string | Yes | The ArcGIS Online item ID of the **web map** containing the layer. |
| `layerId` | string | Yes | The layer identifier within the web map. Format is non-obvious -- see [Gotchas](#gotchas). |

---

## Substitution Points

When reusing this details widget JSON as a template, replace these values:

| Property Path | What to Change | Notes |
|---------------|----------------|-------|
| `id` | Generate a new UUID v4 | Must be unique across the entire dashboard |
| `name` | Set a descriptive name | Shown in the element list; used by actions/selectors |
| `title` | Update field token references | Use `{field/FieldName}` tokens matching target layer fields |
| `datasets[0].dataSource.itemId` | Target web map item ID | The ArcGIS Online item ID of the web map |
| `datasets[0].dataSource.layerId` | Target layer ID | Must match the layer ID within the web map (see [Gotchas](#gotchas)) |
| `datasets[0].maxFeatures` | Adjust if needed | Default `50`; typically only one feature is shown at a time |
| `showTitle` | Toggle title visibility | Set `false` to hide the title bar |
| `showContents` | Toggle content visibility | Set `false` to hide field/attribute content |
| `showMedia` | Toggle media visibility | Set `false` to hide popup media (charts, images) |
| `showAttachments` | Toggle attachment visibility | Set `false` to hide file attachments |

---

## Configuration Variations

> Placeholder for future experiments. Planned areas to capture:

### Custom Text Template (TODO)

The details widget may support a custom rich text template (similar to the list widget's `text` property) for displaying feature attributes in a formatted layout instead of the default popup-style rendering. Capture the JSON structure when a custom text template is configured.

### Media Attachments Display (TODO)

When `showMedia` and `showAttachments` are `true` and the feature layer has attachments enabled, the widget renders attached files (images, documents) below the attribute content. Capture the JSON structure and any additional properties that control media display behavior (e.g., image sizing, attachment filtering).

---

## Gotchas

1. **Details widget requires a selection action to display data.** Unlike most other widgets that display data immediately on load, the details widget shows its `noDataState` until a feature is selected via an action from another widget (e.g., a list click, table row selection, or map feature click). Without wiring an action to feed it a selection, the widget remains blank. See the Actions & Wiring reference (when documented) for how to connect a source widget to a details widget.

2. **`title` uses `{field/FieldName}` tokens, not `{calculated/value}`.** The title property uses the same field token syntax as the list widget: `{field/ExactFieldName}`. This is different from the indicator widget's `{calculated/value}` token. The field name must match the source layer's field name exactly, including case.

3. **`statisticDefinitions` must be empty.** The details widget works with individual feature records, not aggregated statistics. The `statisticDefinitions` array must be present but empty `[]`. Including statistic definitions will cause unexpected behavior.

4. **`datasets[0].name` must be `"main"`.** The details widget expects its primary dataset to be named exactly `"main"`. Using a different name will cause the widget to fail silently (no data displayed, no error).

5. **`itemId` is the web map, not the feature service.** The `dataSource.itemId` points to the web map item that contains the layer, not directly to the feature service or feature layer item. The `layerId` then identifies the specific layer within that web map.

6. **`layerId` format is non-standard.** The `layerId` value `"19b8eed9f02-layer-25"` is not a simple integer. It appears to be a concatenation of an internal map identifier and a layer index. This value must be extracted from the web map's layer configuration or copied from an existing working dashboard -- it cannot be guessed or constructed from the layer's position alone.

7. **`maxFeatures` is set but only one feature displays.** Even though `maxFeatures` defaults to `50`, the details widget only renders information for a single selected feature at a time. The `maxFeatures` value controls how many features are available in the dataset for selection, not how many are displayed simultaneously.

8. **The `show*` boolean properties control popup sections.** The four boolean flags (`showTitle`, `showContents`, `showMedia`, `showAttachments`) correspond to sections of the ArcGIS popup configuration. If the source layer's popup has no media or attachments configured, toggling those flags has no visible effect.
