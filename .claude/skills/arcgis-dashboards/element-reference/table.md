# Table

**Widget type:** `tableWidget`

Displays feature data in a tabular (grid) format with configurable columns, sorting, and selection. Each row represents a feature from the dataset. Tables support field selection, column formatting, row striping, editing, and grid customization.

---

## Minimal JSON

Captured from baseline dashboard snapshot (item `76d584ab867347e7bfb7b74e68936db3`). This is the skeleton version -- a bare table added with no fields configured.

```json
{
  "id": "036287c3-46d9-41ea-b376-f51baf449712",
  "name": "Table (1)",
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
      "maxFeatures": 1000,
      "outFields": ["*"],
      "returnDistinctValues": false,
      "allowSourceDownload": false,
      "allowSummaryDownload": false
    }
  ],
  "type": "tableWidget",
  "dataSettings": {
    "type": "features",
    "valueFields": []
  },
  "tableSettings": {
    "layout": "fit-columns",
    "scale": "medium",
    "hoverText": false,
    "rowStriping": false,
    "selectionMode": "single",
    "verticalGrid": {
      "thickness": 1
    },
    "horizontalGrid": {
      "thickness": 1
    },
    "headerSettings": {
      "rule": {
        "thickness": 3
      }
    }
  },
  "columnSettings": [],
  "editingEnabled": false,
  "editColumnPlacement": "end"
}
```

---

## Properties Reference

### Top-Level Properties

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string (UUID) | Yes | Unique identifier for the widget. Must be unique across the entire dashboard and must match the corresponding layout element ID. |
| `name` | string | Yes | Display name shown in the element list and used for actions/selectors. |
| `type` | string | Yes | Must be `"tableWidget"`. |
| `showLastUpdate` | boolean | No | Whether to show the timestamp of the last data refresh. Default `false`. |
| `datasets` | array | Yes | Array of dataset objects that supply data to the table. See [Data Binding Patterns](#data-binding-patterns). |
| `dataSettings` | object | Yes | Controls which fields appear in the table and the data mode. See [dataSettings](#datasettings). |
| `tableSettings` | object | Yes | Controls visual appearance and interaction behavior of the table grid. See [tableSettings](#tablesettings). |
| `columnSettings` | array | No | Per-column formatting overrides. Empty `[]` when no fields are configured. See [columnSettings](#columnsettings). |
| `editingEnabled` | boolean | No | Whether inline editing of feature attributes is enabled. Default `false`. |
| `editColumnPlacement` | string | No | Where the edit column appears when editing is enabled. Known values: `"end"`, `"start"`. Default `"end"`. |
| `noDataState` | object | No | Display settings when dataset returns no data. See [State Objects](#state-objects). |
| `noFilterState` | object | No | Display settings when no filter is applied (if the table requires a filter). |

### dataSettings

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Data mode. `"features"` displays individual feature rows. |
| `valueFields` | array of strings | Yes | Field names to display as columns. Empty `[]` means no fields are configured (table will show all fields or be blank depending on layer). When fields are configured, this array lists the exact field names in display order. |

### tableSettings

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `layout` | string | Yes | Column sizing mode. `"fit-columns"` fits columns to the table width. |
| `scale` | string | Yes | Row density. Known values: `"small"`, `"medium"`, `"large"`. Default `"medium"`. |
| `hoverText` | boolean | No | Whether to show tooltip text on hover. Default `false`. |
| `rowStriping` | boolean | No | Whether to alternate row background colors for readability. Default `false`. |
| `selectionMode` | string | No | Row selection behavior. Known values: `"single"`, `"multiple"`, `"none"`. Default `"single"`. |
| `verticalGrid` | object | No | Configuration for vertical (column) grid lines. |
| `verticalGrid.thickness` | number | No | Thickness of vertical grid lines in pixels. Default `1`. |
| `horizontalGrid` | object | No | Configuration for horizontal (row) grid lines. |
| `horizontalGrid.thickness` | number | No | Thickness of horizontal grid lines in pixels. Default `1`. |
| `headerSettings` | object | No | Configuration for the table header row. |
| `headerSettings.rule` | object | No | Configuration for the rule (divider line) below the header. |
| `headerSettings.rule.thickness` | number | No | Thickness of the header rule in pixels. Default `3`. |

### columnSettings

Each entry in the `columnSettings` array defines formatting for one column. The array is empty when no fields are explicitly configured.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `title` | string | Yes | Display title for the column header. Can differ from the raw field name (e.g., `"Manhole ID"` for field `"ManholeID"`). |
| `fieldName` | string | Yes | The data field name this column maps to. Must match a value in `dataSettings.valueFields`. |
| `textAlign` | string | No | Text alignment within cells. Known values: `"left"`, `"right"`, `"center"`. Default `"left"`. |
| `isBold` | boolean | No | Whether cell text is bold. Default `false`. |
| `isItalic` | boolean | No | Whether cell text is italic. Default `false`. |
| `isUnderlined` | boolean | No | Whether cell text is underlined. Default `false`. |

### State Objects

`noDataState` and `noFilterState` share this structure:

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `verticalAlignment` | string | No | Vertical alignment of content. Known values: `"middle"`, `"top"`, `"bottom"`. |
| `showTopCaption` | boolean | No | Whether to show the top caption text in this state. |
| `showBottomCaption` | boolean | No | Whether to show the bottom caption text in this state. |

---

## Data Binding Patterns

### datasets Array

The table expects exactly one dataset in the `datasets` array.

```json
"datasets": [
  {
    "type": "serviceDataset",
    "name": "main",
    "dataSource": { ... },
    "statisticDefinitions": [],
    "maxFeatures": 1000,
    ...
  }
]
```

### serviceDataset

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"serviceDataset"`. |
| `name` | string | Yes | Must be `"main"` for the primary dataset of a table. |
| `dataSource` | object | Yes | Identifies the data source. See [layerDataSource](#layerdatasource). |
| `groupByFields` | array | No | Fields to group by. Usually empty `[]` for tables displaying individual features. |
| `orderByFields` | array | No | Fields to sort by. Empty `[]` means default service order. |
| `statisticDefinitions` | array | No | Must be empty `[]` for feature-mode tables. Tables display individual features, not statistics. |
| `maxFeatures` | number | No | Maximum number of features (rows) to fetch. Default `1000`. |
| `outFields` | array | No | Fields to return from the service. `["*"]` returns all fields. |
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

When reusing this table JSON as a template, replace these values:

| Property Path | What to Change | Notes |
|---------------|----------------|-------|
| `id` | Generate a new UUID v4 | Must be unique across the entire dashboard and must match the layout element ID |
| `name` | Set a descriptive name | Shown in the element list; used by actions/selectors |
| `datasets[0].dataSource.itemId` | Target web map item ID | The ArcGIS Online item ID of the web map |
| `datasets[0].dataSource.layerId` | Target layer ID | Must match the layer ID within the web map (see [Gotchas](#gotchas)) |
| `datasets[0].maxFeatures` | Desired row limit | Default is `1000`; increase for large datasets |
| `dataSettings.valueFields` | Array of field names to display | Must match actual field names in the layer; order determines column order |
| `columnSettings` | One entry per field | Each entry needs `fieldName` matching a `valueFields` entry and a human-readable `title` |
| `tableSettings.selectionMode` | Selection behavior | `"single"`, `"multiple"`, or `"none"` depending on use case |

---

## Configuration Variations

### Skeleton vs. Configured Fields

The primary configuration change when setting up a table is specifying which fields to display. Below is the diff between the skeleton (no fields) and a table with 4 fields configured.

**dataSettings changes:**

Skeleton:
```json
"dataSettings": {
  "type": "features",
  "valueFields": []
}
```

Configured (4 fields):
```json
"dataSettings": {
  "type": "features",
  "valueFields": [
    "ManholeID",
    "DateofInspection",
    "Location",
    "CoverCond"
  ]
}
```

**columnSettings changes:**

Skeleton:
```json
"columnSettings": []
```

Configured (4 fields):
```json
"columnSettings": [
  {
    "title": "Manhole ID",
    "fieldName": "ManholeID",
    "textAlign": "left",
    "isBold": false,
    "isItalic": false,
    "isUnderlined": false
  },
  {
    "title": "Date of Inspection",
    "fieldName": "DateofInspection",
    "textAlign": "left",
    "isBold": false,
    "isItalic": false,
    "isUnderlined": false
  },
  {
    "title": "Location Description",
    "fieldName": "Location",
    "textAlign": "left",
    "isBold": false,
    "isItalic": false,
    "isUnderlined": false
  },
  {
    "title": "Cover Condition",
    "fieldName": "CoverCond",
    "textAlign": "right",
    "isBold": false,
    "isItalic": false,
    "isUnderlined": false
  }
]
```

**Key observations from the diff:**
- Only `dataSettings.valueFields` and `columnSettings` change when fields are configured. All other properties remain identical.
- The `valueFields` array and `columnSettings` array must have the same fields in the same order.
- The `title` in `columnSettings` provides a human-readable label and can differ from the raw `fieldName` (e.g., `"Manhole ID"` vs `"ManholeID"`, `"Location Description"` vs `"Location"`).
- Most columns default to `textAlign: "left"`. Numeric or coded-value fields may be set to `"right"` (as seen with `"CoverCond"`).
- All text styling booleans (`isBold`, `isItalic`, `isUnderlined`) default to `false`.

### Sorting (TODO)

When `orderByFields` is configured in the dataset, capture the format for ascending/descending sort specifications.

### Grouped/Summary Mode (TODO)

Tables may support a grouped or summary mode where `dataSettings.type` changes from `"features"` to another value and `groupByFields` and `statisticDefinitions` are populated.

### Row Actions (TODO)

Tables can trigger actions (e.g., zoom, filter, flash) on row selection. Capture the JSON structure for action wiring.

---

## Gotchas

1. **`statisticDefinitions` must be empty for feature tables.** Unlike the indicator widget which requires a populated `statisticDefinitions` array, the table widget uses `statisticDefinitions: []` (empty). Tables display individual features, not aggregated statistics. Populating this array would change the table's behavior.

2. **`maxFeatures` controls the row limit.** The table dataset includes a `maxFeatures` property (default `1000`) that is not present on the indicator widget's dataset. This caps how many rows the table will fetch. For large datasets, you may need to increase this value, but be aware of performance implications.

3. **`dataSettings.valueFields` and `columnSettings` must stay in sync.** Every field name in `valueFields` should have a corresponding entry in `columnSettings` with a matching `fieldName`. If they fall out of sync, columns may not render correctly or may show unexpected fields.

4. **`columnSettings` `title` is independent of the field alias.** The `title` property is a free-text display label set at the dashboard level, not the field alias from the feature service. You can set it to anything, but it should match user expectations.

5. **`datasets[0].name` must be `"main"`.** Same as the indicator widget -- the table expects its primary dataset to be named exactly `"main"`. Using a different name will cause the widget to fail silently.

6. **`itemId` is the web map, not the feature service.** The `dataSource.itemId` points to the web map item that contains the layer, not directly to the feature service or feature layer item. The `layerId` then identifies the specific layer within that web map.

7. **`layerId` format is non-standard.** The `layerId` value (e.g., `"19b8eed9f02-layer-25"`) is not a simple integer. It appears to be a concatenation of an internal map identifier and a layer index. This value must be extracted from the web map's layer configuration or copied from an existing working dashboard.

8. **No `noValueState` on table widgets.** Unlike the indicator widget, the table does not have a `noValueState` property. It only has `noDataState` and `noFilterState`.

9. **`textAlign: "right"` for numeric fields is a UI convention, not enforced.** The dashboard editor sets `textAlign` to `"right"` for numeric/coded-value fields as a usability convention. You can override this, but right-alignment for numbers improves readability.

10. **Layout element ID must match widget ID.** The table's `id` must appear as an `itemLayoutElement` ID in the `desktopView.layout` tree. If the IDs do not match, the table will not be positioned in the layout.
