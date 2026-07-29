# List

**Widget type:** `listWidget`

Displays a scrollable list of individual features from a data source, rendering one line item per feature. Unlike indicators and charts that compute statistics, the list operates on raw feature records and uses field tokens (e.g., `{field/FieldName}`) to display attribute values for each row. Supports single or multi-selection, optional icons derived from layer symbology, and an optional search/filter bar.

---

## Minimal JSON

Captured from list-skeleton snapshot (item `76d584ab867347e7bfb7b74e68936db3`).

```json
{
  "id": "3493dd51-fc6a-4545-9619-e527146832c4",
  "name": "List (1)",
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
      "maxFeatures": 25,
      "outFields": ["*"],
      "returnDistinctValues": false,
      "allowSourceDownload": false,
      "allowSummaryDownload": false
    }
  ],
  "type": "listWidget",
  "selectionMode": "single",
  "iconType": "symbol",
  "text": "{field/Location}",
  "showFilter": false
}
```

---

## Properties Reference

### Top-Level Properties

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string (UUID) | Yes | Unique identifier for the widget. Must be unique across the entire dashboard. |
| `name` | string | Yes | Display name shown in the element list and used for actions/selectors. |
| `type` | string | Yes | Must be `"listWidget"`. |
| `showLastUpdate` | boolean | No | Whether to show the timestamp of the last data refresh. Default `false`. |
| `datasets` | array | Yes | Array of dataset objects that supply data to the list. See [Data Binding Patterns](#data-binding-patterns). |
| `selectionMode` | string | No | How users can select list items. Known values: `"single"`, `"multi"`, `"none"`. Default `"single"`. |
| `iconType` | string | No | What icon to show next to each list item. Known values: `"symbol"` (uses the layer's symbology), `"none"`. Default `"symbol"`. |
| `text` | string | Yes | Template string for each list item's display text. Uses field tokens like `{field/FieldName}` to insert feature attribute values. |
| `showFilter` | boolean | No | Whether to show a search/filter bar at the top of the list for users to filter items by text. Default `false`. |
| `noDataState` | object | No | Display settings when dataset returns no data. See [State Objects](#state-objects). |
| `noFilterState` | object | No | Display settings when no filter is applied (if the list requires a filter). |

### State Objects

`noDataState` and `noFilterState` share this structure:

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `verticalAlignment` | string | No | Vertical alignment of content. Known values: `"middle"`, `"top"`, `"bottom"`. |
| `showTopCaption` | boolean | No | Whether to show the top caption text in this state. |
| `showBottomCaption` | boolean | No | Whether to show the bottom caption text in this state. |

---

## Data Binding Patterns

### How List Data Binding Differs from Other Widgets

The list widget operates fundamentally differently from indicators and charts:

- **Indicators** use `statisticDefinitions` to compute a single aggregate value (count, sum, avg, etc.) and display it with the `{calculated/value}` token.
- **Charts** use `statisticDefinitions` combined with `groupByFields` to compute aggregated series data.
- **Lists** use **no statistics at all**. The `statisticDefinitions` array is empty `[]`. Instead, the list fetches raw feature records and renders one list item per feature. The `text` property uses `{field/FieldName}` tokens to display individual feature attribute values.

This means:
- No `statisticDefinitions` entries are needed (the array must still be present but empty).
- The `maxFeatures` property controls how many features are fetched (pagination limit).
- The `text` property uses `{field/FieldName}` syntax (not `{calculated/value}`).

### datasets Array

The list expects exactly one dataset in the `datasets` array.

```json
"datasets": [
  {
    "type": "serviceDataset",
    "name": "main",
    "dataSource": { ... },
    "statisticDefinitions": [],
    "maxFeatures": 25,
    ...
  }
]
```

### serviceDataset

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"serviceDataset"`. |
| `name` | string | Yes | Must be `"main"` for the primary dataset of a list. |
| `dataSource` | object | Yes | Identifies the data source. See [layerDataSource](#layerdatasource). |
| `groupByFields` | array | No | Fields to group by. Should be empty `[]` for lists (lists display individual features, not grouped aggregations). |
| `orderByFields` | array | No | Fields to order by. Can contain sort expressions like `"FieldName ASC"` or `"FieldName DESC"` to control list item ordering. Empty `[]` uses the layer's default order. |
| `statisticDefinitions` | array | Yes | Must be an empty array `[]` for lists. Lists display raw features, not statistics. |
| `maxFeatures` | number | No | Maximum number of features to fetch. Default observed: `25`. Controls how many items appear in the list (acts as a pagination limit). |
| `outFields` | array | No | Fields to return. `["*"]` returns all fields. Can be set to a specific array of field names to limit the query. |
| `returnDistinctValues` | boolean | No | Whether to return only distinct values. Default `false`. |
| `allowSourceDownload` | boolean | No | Whether source data download is allowed. Default `false`. |
| `allowSummaryDownload` | boolean | No | Whether summary data download is allowed. Default `false`. |

### layerDataSource

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"layerDataSource"`. |
| `itemId` | string | Yes | The ArcGIS Online item ID of the **web map** containing the layer. |
| `layerId` | string | Yes | The layer identifier within the web map. Format is non-obvious -- see [Gotchas](#gotchas). |

### Text Token Syntax

The `text` property uses field tokens to insert feature attributes into each list item:

| Token Pattern | Description | Example |
|---------------|-------------|---------|
| `{field/FieldName}` | Inserts the value of the named field from each feature. | `{field/Location}` |

Multiple tokens and literal text can be combined in a single `text` string:

```
"{field/ManholeID} - {field/Location}"
```

---

## Substitution Points

When reusing this list JSON as a template, replace these values:

| Property Path | What to Change | Notes |
|---------------|----------------|-------|
| `id` | Generate a new UUID v4 | Must be unique across the entire dashboard |
| `name` | Set a descriptive name | Shown in the element list; used by actions/selectors |
| `datasets[0].dataSource.itemId` | Target web map item ID | The ArcGIS Online item ID of the web map |
| `datasets[0].dataSource.layerId` | Target layer ID | Must match the layer ID within the web map (see [Gotchas](#gotchas)) |
| `text` | Display template for each row | Use `{field/FieldName}` tokens matching fields from your target layer |
| `datasets[0].maxFeatures` | Number of items to fetch | Adjust based on expected data volume and display needs |
| `datasets[0].orderByFields` | Sort order | Add entries like `"FieldName ASC"` or `"FieldName DESC"` to control item ordering |
| `selectionMode` | Selection behavior | `"single"`, `"multi"`, or `"none"` depending on interactivity needs |
| `iconType` | Icon display | `"symbol"` to show layer symbology icons, `"none"` to hide icons |
| `showFilter` | Filter bar visibility | `true` to allow users to search/filter list items |

---

## Configuration Variations

> Placeholder for future experiments. Planned areas to capture:

### Custom Templates

The `text` property accepts inline HTML markup for rich formatting. The only property that changes between a skeleton list and a configured template list is `text` -- no additional properties are introduced.

**Skeleton (single field, no formatting):**

```json
"text": "{field/Location}"
```

**Configured (multi-field with HTML formatting):**

```json
"text": "<p><strong>{field/Location}</strong></p><p>Cover: {field/CoverCond} | Date: {field/DateofInspection}</p>"
```

**Rules:**

- `<p>` tags create separate lines within each list item (this is how multi-line items work -- there is no separate multi-line property).
- `<strong>`, `<em>`, and other inline HTML tags apply formatting to text and field tokens.
- Multiple `{field/FieldName}` tokens can be combined with literal text in a single template.
- Literal separator characters (pipes, dashes, colons, etc.) work as plain text between tokens.
- Field names must exactly match the service field names (case-sensitive).

**Available fields from the Manhole Inspection layer (test dashboard):** DateofInspection, Location, ManholeID, CoverCond, CastingConditon, BarrelCond, StepCondition.

### Icon Integration (TODO)

The `iconType` property is set to `"symbol"` in the baseline, which uses the layer's renderer symbology. Investigate other possible values and whether custom icon URLs or Arcade-driven icons are supported. Capture the JSON differences when icon settings are changed.

### Selection Actions (TODO)

When `selectionMode` is `"single"` or `"multi"`, the list can drive actions on other dashboard elements (e.g., filtering a map, updating an indicator). The wiring is configured through `elementMappings` at the dashboard root level and/or through action objects. Capture the JSON for a list that filters a map on selection.

### Sorted and Filtered Lists (TODO)

Capture the JSON when `orderByFields` is populated with sort expressions and when `showFilter` is `true`. Document any additional filter configuration properties that appear.

---

## Gotchas

1. **`statisticDefinitions` must be empty, not absent.** The list widget fetches raw features, not statistics. The `statisticDefinitions` array must still be present in the dataset object but must be empty `[]`. Removing the property entirely may cause unexpected behavior.

2. **`{field/FieldName}` is not `{calculated/value}`.** The list uses `{field/FieldName}` tokens to reference individual feature attributes, not the `{calculated/value}` token used by indicators. Using `{calculated/value}` in a list will not work because there is no statistic calculation. Conversely, `{field/FieldName}` tokens will not work in indicators configured for `valueType: "statistic"`.

3. **`maxFeatures` limits what the user sees.** The `maxFeatures` property (default `25` in the skeleton) limits the number of features fetched from the service. If the layer has more features than this limit, the list will only show the first N features (based on sort order). Increase this value if you need to display more items, but be aware of performance implications.

4. **`datasets[0].name` must be `"main"`.** Same as other widget types, the list expects its primary dataset to be named exactly `"main"`. Using a different name will cause the widget to fail silently.

5. **layerId format is non-standard.** The `layerId` value `"19b8eed9f02-layer-25"` is not a simple integer. It appears to be a concatenation of an internal map identifier and a layer index. This value must be extracted from the web map's layer configuration or copied from an existing working dashboard -- it cannot be guessed or constructed from the layer's position alone.

6. **`itemId` is the web map, not the feature service.** The `dataSource.itemId` points to the web map item that contains the layer, not directly to the feature service or feature layer item. The `layerId` then identifies the specific layer within that web map.

7. **Field names in tokens are case-sensitive.** The field name inside `{field/FieldName}` must exactly match the field name as defined in the feature service. A mismatch in capitalization will result in blank values in the list display.

8. **Empty `orderByFields` uses default service order.** When `orderByFields` is `[]`, the list items appear in whatever default order the feature service returns (typically by OBJECTID). To control ordering, add entries like `"FieldName ASC"` or `"FieldName DESC"`.

9. **No `noValueState` for lists.** Unlike the indicator widget, the list widget does not have a `noValueState` property. This makes sense because lists display features rather than a single computed value -- the concept of "no value" does not apply in the same way. The list uses `noDataState` (no features returned) and `noFilterState` (no filter applied) instead.
