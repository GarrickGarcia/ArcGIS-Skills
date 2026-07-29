# Indicator

**Widget type:** `indicatorWidget`

Displays a single numeric value (statistic or feature attribute) with optional top/bottom captions. Supports comparison modes (previous value, target value) and flexible number formatting.

---

## Minimal JSON

Captured from baseline dashboard snapshot (item `76d584ab867347e7bfb7b74e68936db3`).

```json
{
  "id": "b01a43d0-5e4a-42a1-a109-1d7d48125ae0",
  "name": "Indicator (1)",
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
      "statisticDefinitions": [
        {
          "onStatisticField": "OBJECTID",
          "statisticType": "count",
          "outStatisticFieldName": "COUNT_OBJECTID"
        }
      ],
      "outFields": ["*"],
      "returnDistinctValues": false,
      "allowSourceDownload": false,
      "allowSummaryDownload": false
    }
  ],
  "type": "indicatorWidget",
  "defaultSettings": {
    "topSection": {
      "fontSize": 80,
      "textInfo": {}
    },
    "middleSection": {
      "fontSize": 160,
      "textInfo": {
        "text": "{calculated/value}"
      }
    },
    "bottomSection": {
      "fontSize": 80,
      "textInfo": {}
    }
  },
  "comparison": "none",
  "valueFormat": {
    "name": "value",
    "prefix": true,
    "style": "decimal",
    "useGrouping": true,
    "maximumFractionDigits": 1
  },
  "percentageFormat": {
    "name": "percentage",
    "prefix": false,
    "style": "percent",
    "useGrouping": true
  },
  "ratioFormat": {
    "name": "ratio",
    "prefix": false,
    "style": "decimal",
    "useGrouping": true,
    "maximumFractionDigits": 2
  },
  "valueType": "statistic",
  "noValueState": {
    "verticalAlignment": "middle",
    "showTopCaption": true,
    "showBottomCaption": true
  }
}
```

---

## Properties Reference

### Top-Level Properties

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string (UUID) | Yes | Unique identifier for the widget. Must be unique across the entire dashboard. |
| `name` | string | Yes | Display name shown in the element list and used for actions/selectors. |
| `type` | string | Yes | Must be `"indicatorWidget"`. |
| `showLastUpdate` | boolean | No | Whether to show the timestamp of the last data refresh. Default `false`. |
| `datasets` | array | Yes | Array of dataset objects that supply data to the indicator. See [Data Binding Patterns](#data-binding-patterns). |
| `defaultSettings` | object | Yes | Controls the visual layout of the three text sections. See [defaultSettings](#defaultsettings). |
| `comparison` | string | No | Comparison mode. Known values: `"none"`, `"previous"`, `"target"`. Default `"none"`. |
| `valueFormat` | object | No | Number formatting for the primary value. See [Number Format Objects](#number-format-objects). |
| `percentageFormat` | object | No | Number formatting when displaying a percentage (used in comparison modes). |
| `ratioFormat` | object | No | Number formatting when displaying a ratio (used in comparison modes). |
| `valueType` | string | Yes | How the value is obtained. `"statistic"` = aggregation query, `"feature"` = single feature attribute. |
| `noDataState` | object | No | Display settings when dataset returns no data. See [State Objects](#state-objects). |
| `noFilterState` | object | No | Display settings when no filter is applied (if the indicator requires a filter). |
| `noValueState` | object | No | Display settings when the calculated value is null/undefined. |

### defaultSettings

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `topSection` | object | Yes | Configuration for the top caption area. |
| `middleSection` | object | Yes | Configuration for the main value display area. |
| `bottomSection` | object | Yes | Configuration for the bottom caption area. |

Each section object has:

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `fontSize` | number | Yes | Font size as a percentage of the default. `80` = 80%, `160` = 160%. |
| `textInfo` | object | Yes | Text content configuration. Can be empty `{}` for no text. |
| `textInfo.text` | string | No | The display text. Supports tokens like `{calculated/value}`. If omitted or `textInfo` is `{}`, the section is blank. |

### Number Format Objects

All three format objects (`valueFormat`, `percentageFormat`, `ratioFormat`) share this structure:

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `name` | string | Yes | Identifier for the format: `"value"`, `"percentage"`, or `"ratio"`. |
| `prefix` | boolean | No | Whether to show a prefix (e.g., +/- sign for comparison). |
| `style` | string | Yes | Number style. Known values: `"decimal"`, `"percent"`. |
| `useGrouping` | boolean | No | Whether to use thousands separators (commas). Default `true`. |
| `maximumFractionDigits` | number | No | Maximum decimal places to display. |

### State Objects

`noDataState`, `noFilterState`, and `noValueState` share this structure:

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `verticalAlignment` | string | No | Vertical alignment of content. Known values: `"middle"`, `"top"`, `"bottom"`. |
| `showTopCaption` | boolean | No | Whether to show the top section text in this state. |
| `showBottomCaption` | boolean | No | Whether to show the bottom section text in this state. |

---

## Data Binding Patterns

### datasets Array

The indicator expects exactly one dataset in the `datasets` array.

```json
"datasets": [
  {
    "type": "serviceDataset",
    "name": "main",
    "dataSource": { ... },
    "statisticDefinitions": [ ... ],
    ...
  }
]
```

### serviceDataset

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"serviceDataset"`. |
| `name` | string | Yes | Must be `"main"` for the primary dataset of an indicator. |
| `dataSource` | object | Yes | Identifies the data source. See [layerDataSource](#layerdatasource). |
| `groupByFields` | array | No | Fields to group by. Usually empty `[]` for indicators. |
| `orderByFields` | array | No | Fields to order by. Usually empty `[]` for indicators. |
| `statisticDefinitions` | array | Conditional | Required when `valueType` is `"statistic"`. Defines the aggregation(s). |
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

### statisticDefinitions

Each entry in the array defines one aggregation:

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `onStatisticField` | string | Yes | The field name to aggregate. |
| `statisticType` | string | Yes | Aggregation type: `"count"`, `"sum"`, `"avg"`, `"min"`, `"max"`, `"stddev"`, `"var"`. |
| `outStatisticFieldName` | string | Yes | Alias for the result. Convention is `STATTYPE_FIELDNAME` (e.g., `"COUNT_OBJECTID"`). |

---

## Substitution Points

When reusing this indicator JSON as a template, replace these values:

| Property Path | What to Change | Notes |
|---------------|----------------|-------|
| `id` | Generate a new UUID v4 | Must be unique across the entire dashboard |
| `name` | Set a descriptive name | Shown in the element list; used by actions/selectors |
| `datasets[0].dataSource.itemId` | Target web map item ID | The ArcGIS Online item ID of the web map |
| `datasets[0].dataSource.layerId` | Target layer ID | Must match the layer ID within the web map (see [Gotchas](#gotchas)) |
| `datasets[0].statisticDefinitions[0].onStatisticField` | Target field name | The field to aggregate |
| `datasets[0].statisticDefinitions[0].statisticType` | Desired aggregation | `"count"`, `"sum"`, `"avg"`, `"min"`, `"max"` |
| `datasets[0].statisticDefinitions[0].outStatisticFieldName` | Update alias to match | Convention: `STATTYPE_FIELDNAME` |
| `defaultSettings.topSection.textInfo.text` | Top caption text | Set to a label string or omit for blank |
| `defaultSettings.middleSection.textInfo.text` | Value display text | Usually `"{calculated/value}"` to show the statistic |
| `defaultSettings.bottomSection.textInfo.text` | Bottom caption text | Set to a label string or omit for blank |
| `valueFormat.maximumFractionDigits` | Decimal precision | `0` for integers, `1` or `2` for decimals |

---

## Configuration Variations

> Placeholder for future experiments. Planned areas to capture:

### Comparison Mode (TODO)

When `comparison` is set to `"previous"` or `"target"`, additional properties appear for the reference value/dataset. The `percentageFormat` and `ratioFormat` objects become active for displaying the comparison result.

### Arcade Expressions (TODO)

Indicators may support Arcade expressions for calculated values instead of simple statistics. Capture the JSON structure when an Arcade expression is configured.

### Conditional Formatting (TODO)

Indicators can change color/icon based on value thresholds. Capture the JSON structure for conditional formatting rules (likely within `defaultSettings` or a sibling property).

### Feature Value Mode (TODO)

When `valueType` is `"feature"`, the indicator displays a single feature attribute instead of a statistic. The `statisticDefinitions` array would be absent or empty, and `textInfo.text` would reference a field token directly.

---

## Gotchas

1. **layerId format is non-standard.** The `layerId` value `"19b8eed9f02-layer-25"` is not a simple integer. It appears to be a concatenation of an internal map identifier and a layer index. This value must be extracted from the web map's layer configuration or copied from an existing working dashboard -- it cannot be guessed or constructed from the layer's position alone.

2. **`{calculated/value}` is a token, not a field reference.** The `middleSection.textInfo.text` value `"{calculated/value}"` is a special dashboard token that resolves to the result of the statistic query. It is not a feature attribute reference like `{FIELDNAME}`. Do not replace it with a field name unless switching to `valueType: "feature"`.

3. **`datasets[0].name` must be `"main"`.** The indicator widget expects its primary dataset to be named exactly `"main"`. Using a different name will cause the widget to fail silently (no data displayed, no error).

4. **`fontSize` is a percentage, not pixels.** The `fontSize` values (e.g., `80`, `160`) represent a percentage of the default font size, not pixel values. `100` would be the default size; `160` is 60% larger.

5. **`outStatisticFieldName` must match the token system.** If you change the `outStatisticFieldName`, ensure any Arcade expressions or conditional formatting rules that reference it are also updated. The `{calculated/value}` token abstracts this away for simple cases.

6. **Empty `textInfo` vs. missing `textInfo`.** An empty object `{}` means the section exists but displays nothing. The `textInfo` property itself should always be present on each section -- do not omit it entirely, as this may cause rendering issues.

7. **`itemId` is the web map, not the feature service.** The `dataSource.itemId` points to the web map item that contains the layer, not directly to the feature service or feature layer item. The `layerId` then identifies the specific layer within that web map.
