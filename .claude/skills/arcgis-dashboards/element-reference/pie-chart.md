# Pie Chart

**Widget type:** `pieChartWidget`

Displays data as proportional slices of a circle, with each slice representing a category value. Categories are defined by a `groupByFields` field, and slice sizes are driven by a statistic aggregation. Supports unique-value color rendering, data labels (value, percentage, or label), donut mode via `innerRadius`, slice grouping for small values, and a configurable legend. Unlike the serial chart, the pie chart has no axes -- it uses a single `pieSeries` inside `chartConfig` with a `chartRenderer` for color assignment.

---

## Minimal JSON

Captured from pie chart skeleton snapshot (item `76d584ab867347e7bfb7b74e68936db3`). This example shows a pie chart grouped by a text field (`CoverCond`) with a count statistic and unique-value color mapping.

```json
{
  "id": "fe8420f9-c6a9-49f2-8696-3604e3b6bff2",
  "name": "Pie chart (1)",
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
      "groupByFields": [
        "CoverCond"
      ],
      "orderByFields": [],
      "statisticDefinitions": [
        {
          "onStatisticField": "OBJECTID",
          "statisticType": "count",
          "outStatisticFieldName": "COUNT_OBJECTID"
        }
      ],
      "outFields": [
        "*"
      ],
      "returnDistinctValues": false,
      "allowSourceDownload": false,
      "allowSummaryDownload": false
    }
  ],
  "actionMode": "monoSelection",
  "categoryType": "groupByValues",
  "type": "pieChartWidget",
  "chartConfig": {
    "version": "24.4.0",
    "type": "chart",
    "orderOptions": {},
    "colorMatch": true,
    "chartRenderer": {
      "type": "uniqueValue",
      "field1": "CoverCond",
      "uniqueValueInfos": [
        {
          "label": "Unknown",
          "symbol": {
            "type": "esriSFS",
            "style": "esriSFSSolid",
            "color": [20, 158, 206, 255],
            "outline": {
              "type": "esriSLS",
              "style": "esriSLSSolid",
              "width": 0
            }
          },
          "value": "Unknown"
        },
        {
          "label": "Very Poor",
          "symbol": {
            "type": "esriSFS",
            "style": "esriSFSSolid",
            "color": [0, 122, 194, 255],
            "outline": {
              "type": "esriSLS",
              "style": "esriSLSSolid",
              "width": 0
            }
          },
          "value": "Very Poor"
        },
        {
          "label": "Poor",
          "symbol": {
            "type": "esriSFS",
            "style": "esriSFSSolid",
            "color": [167, 198, 54, 255],
            "outline": {
              "type": "esriSLS",
              "style": "esriSLSSolid",
              "width": 0
            }
          },
          "value": "Poor"
        },
        {
          "label": "Fair",
          "symbol": {
            "type": "esriSFS",
            "style": "esriSFSSolid",
            "color": [158, 85, 156, 255],
            "outline": {
              "type": "esriSLS",
              "style": "esriSLSSolid",
              "width": 0
            }
          },
          "value": "Fair"
        },
        {
          "label": "Good",
          "symbol": {
            "type": "esriSFS",
            "style": "esriSFSSolid",
            "color": [252, 146, 31, 255],
            "outline": {
              "type": "esriSLS",
              "style": "esriSLSSolid",
              "width": 0
            }
          },
          "value": "Good"
        },
        {
          "label": "Very Good",
          "symbol": {
            "type": "esriSFS",
            "style": "esriSFSSolid",
            "color": [255, 222, 62, 255],
            "outline": {
              "type": "esriSLS",
              "style": "esriSLSSolid",
              "width": 0
            }
          },
          "value": "Very Good"
        },
        {
          "label": "Excellent",
          "symbol": {
            "type": "esriSFS",
            "style": "esriSFSSolid",
            "color": [84, 153, 77, 255],
            "outline": {
              "type": "esriSLS",
              "style": "esriSLSSolid",
              "width": 0
            }
          },
          "value": "Excellent"
        },
        {
          "label": "null",
          "symbol": {
            "type": "esriSFS",
            "style": "esriSFSSolid",
            "color": [214, 214, 214, 255],
            "outline": {
              "type": "esriSLS",
              "style": "esriSLSSolid",
              "width": 0
            }
          },
          "value": null
        },
        {
          "label": "blank",
          "symbol": {
            "type": "esriSFS",
            "style": "esriSFSSolid",
            "color": [214, 214, 214, 255],
            "outline": {
              "type": "esriSLS",
              "style": "esriSLSSolid",
              "width": 0
            }
          },
          "value": ""
        }
      ]
    },
    "series": [
      {
        "type": "pieSeries",
        "id": "main",
        "name": "main",
        "x": "CoverCond",
        "dataLabels": {
          "type": "chartText",
          "visible": true,
          "content": {
            "type": "esriTS",
            "angle": 0,
            "font": {
              "family": "inherit",
              "style": "normal",
              "weight": "normal"
            }
          }
        },
        "dataTooltipVisible": true,
        "dataTooltipReverseColor": true,
        "optimizeDataLabelsOverlapping": true,
        "alignDataLabels": true,
        "innerRadius": 0,
        "startAngle": 270,
        "y": "COUNT_OBJECTID",
        "ticks": {
          "type": "pieTick",
          "lineSymbol": {
            "type": "esriSLS",
            "style": "esriSLSSolid",
            "color": [214, 214, 214, 127.5]
          }
        },
        "fillSymbol": {
          "type": "esriSFS",
          "style": "esriSFSSolid",
          "color": [214, 214, 214, 255],
          "outline": {
            "type": "esriSLS",
            "style": "esriSLSSolid",
            "width": 0
          }
        },
        "dataLabelsOffset": 10,
        "sliceGrouping": {
          "sliceId": "__other-slice__",
          "percentageThreshold": 0,
          "fillSymbol": {
            "type": "esriSFS",
            "style": "esriSFSSolid",
            "color": [214, 214, 214, 255],
            "outline": {
              "type": "esriSLS",
              "style": "esriSLSSolid",
              "width": 0
            }
          }
        }
      }
    ],
    "legend": {
      "type": "chartLegend",
      "visible": false,
      "body": {
        "type": "esriTS",
        "angle": 0,
        "font": {
          "family": "inherit",
          "size": 11,
          "style": "normal",
          "weight": "normal"
        }
      },
      "position": "bottom",
      "displayPercentage": false,
      "displayNumericValue": true,
      "labelMaxWidth": 100,
      "valueLabelMaxWidth": 50
    }
  },
  "dataLabelsFormat": "percentage",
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
    "useGrouping": true,
    "maximumFractionDigits": 2
  }
}
```

---

## Properties Reference

### Top-Level Properties

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string (UUID) | Yes | Unique identifier for the widget. Must be unique across the entire dashboard and must match the corresponding layout element ID. |
| `name` | string | Yes | Display name shown in the element list and used for actions/selectors. |
| `type` | string | Yes | Must be `"pieChartWidget"`. |
| `showLastUpdate` | boolean | No | Whether to show the timestamp of the last data refresh. Default `false`. |
| `datasets` | array | Yes | Array of dataset objects supplying data to the chart. See [Data Binding Patterns](#data-binding-patterns). |
| `actionMode` | string | No | How user selections behave. Known values: `"monoSelection"` (one slice at a time), `"multiSelection"` (multiple slices), `"none"`. Default observed: `"monoSelection"`. |
| `categoryType` | string | Yes | How category values are determined. Known values: `"groupByValues"` (categories come from `groupByFields`), `"features"` (each feature is a category). |
| `chartConfig` | object | Yes | The full chart rendering configuration. Contains renderer, series, and legend. See [chartConfig Object](#chartconfig-object). |
| `dataLabelsFormat` | string | No | What data labels display on each slice. Known values: `"percentage"` (show percent of total), `"value"` (show raw count/stat), `"label"` (show category name). |
| `valueFormat` | object | No | Number formatting for raw statistic values (used when `dataLabelsFormat` is `"value"` or in tooltips). See [Number Format Objects](#number-format-objects). |
| `percentageFormat` | object | No | Number formatting for percentage display (used when `dataLabelsFormat` is `"percentage"` or in tooltips). |
| `noDataState` | object | No | Display settings when dataset returns no data. See [State Objects](#state-objects). |
| `noFilterState` | object | No | Display settings when no filter is applied (if the chart requires a filter). |

### Number Format Objects

Both `valueFormat` and `percentageFormat` share this structure:

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `name` | string | Yes | Identifier for the format: `"value"` or `"percentage"`. |
| `prefix` | boolean | No | Whether to show a number prefix (e.g., SI unit prefix like k, M). |
| `style` | string | Yes | Number style. `"decimal"` for raw values, `"percent"` for percentages. |
| `useGrouping` | boolean | No | Whether to use thousands separators (commas). Default `true`. |
| `maximumFractionDigits` | number | No | Maximum decimal places to display. |

### State Objects

`noDataState` and `noFilterState` share this structure:

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `verticalAlignment` | string | No | Vertical alignment of content. Known values: `"middle"`, `"top"`, `"bottom"`. |
| `showTopCaption` | boolean | No | Whether to show the top caption text in this state. |
| `showBottomCaption` | boolean | No | Whether to show the bottom caption text in this state. |

---

## chartConfig Object

The `chartConfig` object is the core rendering engine configuration. The pie chart's `chartConfig` differs significantly from the serial chart: it has **no `axes` array** (pie charts have no X/Y axes), uses a **`chartRenderer`** for color assignment, and its single series is of type `pieSeries` rather than `lineSeries`/`barSeries`.

### Top-Level chartConfig Properties

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `version` | string | Yes | Chart engine version string. Observed: `"24.4.0"`. |
| `type` | string | Yes | Must be `"chart"`. |
| `orderOptions` | object | No | Ordering configuration. Empty object `{}` means default ordering. |
| `colorMatch` | boolean | No | Whether to match colors from the renderer to specific category values. Default `true` for pie charts (each category gets a distinct color from `chartRenderer`). |
| `chartRenderer` | object | Conditional | Defines the color mapping for slices. Required when `colorMatch` is `true`. See [chartRenderer Object](#chartrenderer-object). |
| `series` | array | Yes | Array containing exactly one `pieSeries` object. See [pieSeries Object](#pieseries-object). |
| `legend` | object | No | Legend display configuration. See [Legend Object](#legend-object). |

### chartRenderer Object

The `chartRenderer` maps category values to fill colors for each pie slice. This is unique to the pie chart -- the serial chart does not use a `chartRenderer`.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"uniqueValue"`. |
| `field1` | string | Yes | The field used for categorization. Must match `groupByFields[0]` and `series[0].x`. |
| `uniqueValueInfos` | array | Yes | Array of value-to-symbol mappings. One entry per unique category value, plus optional entries for `null` and blank values. See [uniqueValueInfos Entry](#uniquevalueinfos-entry). |

#### uniqueValueInfos Entry

Each entry in the `uniqueValueInfos` array maps a single category value to a visual symbol (color):

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `label` | string | Yes | Display label for this category value. Shown in legend and tooltips. |
| `value` | string or null | Yes | The raw field value to match. Use `null` for null values and `""` (empty string) for blank values. |
| `symbol` | object | Yes | Fill symbol for this slice. See [Fill Symbol (esriSFS)](#fill-symbol-esrisfs). |

### Fill Symbol (esriSFS)

Used for pie slice rendering in both `chartRenderer.uniqueValueInfos` and `pieSeries.fillSymbol`/`sliceGrouping.fillSymbol`.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"esriSFS"`. |
| `style` | string | Yes | Fill style. Known values: `"esriSFSSolid"`. |
| `color` | array | Yes | RGBA color array `[R, G, B, A]`. Each value 0-255. |
| `outline` | object | No | Outline symbol for the slice edge. See [Line Symbol (esriSLS)](#line-symbol-esrisls). |

### Line Symbol (esriSLS)

Used for slice outlines and tick lines.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"esriSLS"`. |
| `style` | string | Yes | Line style: `"esriSLSSolid"`, `"esriSLSDash"`, `"esriSLSDot"`, `"esriSLSDashDot"`, `"esriSLSNull"`. |
| `color` | array | No | RGBA color array `[R, G, B, A]`. Each value 0-255. May be absent on outlines with `width: 0`. |
| `width` | number | No | Line width in pixels. `0` means no visible outline. |

### pieSeries Object

The pie chart has exactly one series in `chartConfig.series`, always of type `pieSeries`. This is structurally different from the serial chart's `lineSeries`/`barSeries`.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"pieSeries"`. |
| `id` | string | Yes | Series identifier. Observed value: `"main"`. |
| `name` | string | Yes | Series name. Observed value: `"main"`. |
| `x` | string | Yes | Field name for category (slice labels). Must match `groupByFields[0]` and `chartRenderer.field1`. |
| `y` | string | Yes | Field name for slice values (sizes). Must match `statisticDefinitions[0].outStatisticFieldName`. |
| `dataLabels` | object | No | Data label text configuration. See [chartText Object](#charttext-object). |
| `dataTooltipVisible` | boolean | No | Whether to show tooltips on hover. Default `true`. |
| `dataTooltipReverseColor` | boolean | No | Whether to reverse tooltip text/background colors. Default `true`. |
| `optimizeDataLabelsOverlapping` | boolean | No | Whether to automatically reposition labels to avoid overlapping. Default `true`. |
| `alignDataLabels` | boolean | No | Whether to align data labels in columns outside the pie for readability. Default `true`. |
| `innerRadius` | number | No | Inner radius as a proportion (0 to less than 1). `0` = solid pie, `>0` = donut chart. E.g., `0.5` creates a donut with inner radius at 50% of outer radius. |
| `startAngle` | number | No | Angle in degrees where the first slice starts. `270` = top (12 o'clock position). Default `270`. |
| `ticks` | object | No | Tick/leader line configuration connecting labels to slices. See [ticks Object](#ticks-object). |
| `fillSymbol` | object | No | Default fill symbol used when a slice does not match any `uniqueValueInfos` entry. See [Fill Symbol (esriSFS)](#fill-symbol-esrisfs). |
| `dataLabelsOffset` | number | No | Distance in pixels between the pie edge and the data labels. Default `10`. |
| `sliceGrouping` | object | No | Configuration for grouping small slices into an "Other" category. See [sliceGrouping Object](#slicegrouping-object). |

#### ticks Object

Leader lines connecting data labels to their corresponding slices.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"pieTick"`. |
| `lineSymbol` | object | Yes | Line symbol for the tick lines. See [Line Symbol (esriSLS)](#line-symbol-esrisls). Note: the observed color uses a fractional alpha value (`127.5`) for semi-transparency. |

#### sliceGrouping Object

Controls how small slices are combined into a single "Other" group.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `sliceId` | string | Yes | Identifier for the grouped slice. Must be `"__other-slice__"`. |
| `percentageThreshold` | number | Yes | Slices with a percentage smaller than this threshold are grouped into the "Other" slice. `0` = no grouping (all slices shown individually). E.g., `5` would group any slice under 5% into "Other". |
| `fillSymbol` | object | Yes | Fill symbol for the grouped "Other" slice. See [Fill Symbol (esriSFS)](#fill-symbol-esrisfs). |

### chartText Object

Used for data labels in the pie series.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"chartText"`. |
| `visible` | boolean | No | Whether the text element is visible. |
| `content` | object | Yes | Text symbol configuration. See [esriTS Object](#esrits-object). |

### esriTS Object

The Esri Text Symbol object used within chartText.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"esriTS"`. |
| `angle` | number | No | Text rotation angle in degrees. `0` = horizontal. |
| `font` | object | Yes | Font configuration. |
| `font.family` | string | No | Font family. `"inherit"` uses the dashboard theme font. |
| `font.size` | number | No | Font size in points. Only observed in the legend `body` (value `11`). |
| `font.style` | string | No | Font style: `"normal"`, `"italic"`. |
| `font.weight` | string | No | Font weight: `"normal"`, `"bold"`. |

### Legend Object

The pie chart legend has additional properties compared to the serial chart legend.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"chartLegend"`. |
| `visible` | boolean | No | Whether the legend is shown. Default `false`. |
| `body` | object | No | Legend text symbol (raw esriTS object, not wrapped in chartText). |
| `position` | string | No | Legend position: `"bottom"`, `"top"`, `"left"`, `"right"`. |
| `displayPercentage` | boolean | No | Whether to show percentage values next to each legend entry. Default `false`. Pie-chart-specific property not present on serial chart legend. |
| `displayNumericValue` | boolean | No | Whether to show raw numeric values next to each legend entry. Default `true`. Pie-chart-specific property not present on serial chart legend. |
| `labelMaxWidth` | number | No | Maximum width in pixels for legend entry labels before truncation. Default `100`. Pie-chart-specific. |
| `valueLabelMaxWidth` | number | No | Maximum width in pixels for legend value labels before truncation. Default `50`. Pie-chart-specific. |

---

## Data Binding Patterns

### datasets Array

The pie chart expects exactly one dataset in the `datasets` array, similar to the serial chart and indicator widgets.

```json
"datasets": [
  {
    "type": "serviceDataset",
    "name": "main",
    "dataSource": { ... },
    "groupByFields": ["CoverCond"],
    "orderByFields": [],
    "statisticDefinitions": [ ... ],
    ...
  }
]
```

### Key Differences from Serial Chart Dataset

The pie chart dataset is structurally similar to the serial chart but with some behavioral differences:

| Property | Serial Chart Usage | Pie Chart Usage |
|----------|-------------------|-----------------|
| `groupByFields` | Category field for X-axis (e.g., `["DateofInspection"]`) | Category field for slices (e.g., `["CoverCond"]`) |
| `orderByFields` | Sort order for categories (e.g., `["DateofInspection ASC"]`) | Typically empty `[]` -- slice ordering is controlled by the chart engine, not a SQL sort |
| `statisticDefinitions` | Aggregation per X-axis bucket | Aggregation per slice category |

### serviceDataset

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"serviceDataset"`. |
| `name` | string | Yes | Must be `"main"` for the primary dataset. |
| `dataSource` | object | Yes | Identifies the data source. See [layerDataSource](#layerdatasource). |
| `groupByFields` | array | Yes | Fields to group by. Defines the slice categories. Exactly one field for a pie chart. |
| `orderByFields` | array | No | Typically empty `[]` for pie charts. Slice order is determined by the chart engine. |
| `statisticDefinitions` | array | Yes | Defines the aggregation applied per group. Determines slice sizes. |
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

Each entry defines one aggregation applied per category group:

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `onStatisticField` | string | Yes | The field name to aggregate. |
| `statisticType` | string | Yes | Aggregation type: `"count"`, `"sum"`, `"avg"`, `"min"`, `"max"`, `"stddev"`, `"var"`. |
| `outStatisticFieldName` | string | Yes | Alias for the result. Convention: `STATTYPE_FIELDNAME` (e.g., `"COUNT_OBJECTID"`). Must match `series[0].y` in `chartConfig`. |

### How Categories, Series, and Renderer Connect

The data flow through the pie chart has several linkage points that must be consistent:

```
dataset.groupByFields[0]  -->  series[0].x  -->  chartRenderer.field1
dataset.statisticDefinitions[0].outStatisticFieldName  -->  series[0].y
chartRenderer.uniqueValueInfos[].value  -->  matches actual field values from groupByFields[0]
```

1. `groupByFields[0]` defines the category field (e.g., `"CoverCond"`)
2. `series[0].x` must reference that same field name
3. `chartRenderer.field1` must also reference that same field name
4. `statisticDefinitions[0].outStatisticFieldName` (e.g., `"COUNT_OBJECTID"`) must match `series[0].y`
5. Each `uniqueValueInfos[].value` must match an actual value from the category field
6. Unlike the serial chart, `series[0].id` is `"main"` (not the statistic field name)

---

## Substitution Points

When reusing this pie chart JSON as a template, replace these values:

| Property Path | What to Change | Notes |
|---------------|----------------|-------|
| `id` | Generate a new UUID v4 | Must be unique across the entire dashboard and match the layout element ID |
| `name` | Set a descriptive name | Shown in the element list; used by actions/selectors |
| `datasets[0].dataSource.itemId` | Target web map item ID | The ArcGIS Online item ID of the web map |
| `datasets[0].dataSource.layerId` | Target layer ID | Must match the layer ID within the web map (see [Gotchas](#gotchas)) |
| `datasets[0].groupByFields[0]` | Category field name | The field whose unique values become pie slices |
| `datasets[0].statisticDefinitions[0].onStatisticField` | Target field name | The field to aggregate per category |
| `datasets[0].statisticDefinitions[0].statisticType` | Desired aggregation | `"count"`, `"sum"`, `"avg"`, `"min"`, `"max"` |
| `datasets[0].statisticDefinitions[0].outStatisticFieldName` | Update alias to match | Convention: `STATTYPE_FIELDNAME`. Must also update `series[0].y` |
| `chartConfig.series[0].x` | Category field name | Must match `groupByFields[0]` |
| `chartConfig.series[0].y` | Statistic alias | Must match `outStatisticFieldName` |
| `chartConfig.chartRenderer.field1` | Category field name | Must match `groupByFields[0]` |
| `chartConfig.chartRenderer.uniqueValueInfos` | Rebuild entire array | One entry per expected unique value in the category field, with desired colors. Include `null` and blank entries if needed |
| `dataLabelsFormat` | `"percentage"`, `"value"`, or `"label"` | Controls what text appears on each slice |

---

## Configuration Variations

> Placeholder for future experiments. Planned areas to capture:

### Donut Mode (TODO)

When `chartConfig.series[0].innerRadius` is set to a value greater than `0` (e.g., `0.5`), the pie chart renders as a donut chart with a hollow center. The skeleton has `innerRadius: 0` (solid pie). Capture the JSON when a donut chart is configured to confirm whether any additional properties appear (e.g., center label text).

### Custom Slice Colors (TODO)

The `chartRenderer.uniqueValueInfos` array defines colors per category value. The current skeleton assigns default theme colors. Capture the JSON after assigning custom colors via the UI to confirm the structure stays the same and only `color` arrays change.

### Label Options (TODO)

The `dataLabelsFormat` property controls what the data labels show. The skeleton has `"percentage"`. Capture variations with `"value"` (raw numeric) and `"label"` (category name) to confirm whether `dataLabelsFormat` is the only property that changes, or if additional properties appear in `chartConfig.series[0].dataLabels`.

### Slice Grouping / Max Slices (TODO)

The `sliceGrouping.percentageThreshold` property is set to `0` (no grouping). Capture the JSON when a non-zero threshold is set (e.g., `5`) to confirm slices below 5% are merged into the "__other-slice__" group. Also investigate whether there is a `maxSlices` property or if grouping is the only mechanism for limiting the number of slices.

### Legend Enabled (TODO)

The skeleton has `legend.visible: false`. Capture the JSON with the legend enabled to confirm whether `displayPercentage` and `displayNumericValue` control what appears beside each legend entry, and whether any additional properties emerge.

### Sort Order (TODO)

The skeleton has empty `orderByFields`. Investigate whether `chartConfig.orderOptions` can control slice ordering (e.g., by value descending, alphabetical by label) and capture the JSON when a sort order is applied.

---

## Gotchas

1. **No `axes` array.** Unlike the serial chart which requires a two-entry `axes` array, the pie chart has no axes at all. Do not include an `axes` property in `chartConfig` for a pie chart.

2. **`chartRenderer` is required for color mapping.** The pie chart uses a `chartRenderer` with `type: "uniqueValue"` to assign colors to slices. The serial chart does not have this property. If `colorMatch` is `true` (the default for pie charts), the `chartRenderer` must be present and its `uniqueValueInfos` must cover all expected category values -- unmapped values will fall back to the `fillSymbol` default color (gray).

3. **`series[0].id` is `"main"`, not the statistic field name.** Unlike the serial chart where `series[0].id` matches `outStatisticFieldName` (e.g., `"COUNT_OBJECTID"`), the pie chart series uses `"main"` as both `id` and `name`. The statistic field name only needs to match `series[0].y`.

4. **`field1` must match in three places.** The category field name from `groupByFields[0]` must match `chartConfig.series[0].x` AND `chartConfig.chartRenderer.field1`. If any of these three are inconsistent, slices will not render correctly.

5. **`uniqueValueInfos` must include null and blank entries separately.** Null values use `"value": null` (JSON null, not the string "null") with `"label": "null"`. Blank/empty values use `"value": ""` (empty string) with `"label": "blank"`. If these entries are missing, records with null or blank values may not appear in the chart or may use the default fill color without a legend entry.

6. **`startAngle: 270` places the first slice at 12 o'clock.** The angle is measured clockwise from the 3 o'clock position (standard trigonometric convention). `270` degrees clockwise from 3 o'clock = 12 o'clock (top of the circle). Changing this value rotates where the first slice begins.

7. **`innerRadius` is a proportion, not pixels.** The value `0` means a solid pie. To create a donut, use a value between `0` and `1` exclusive (e.g., `0.5` for a donut with inner radius at half the outer radius). A value of `1` would leave no visible chart.

8. **`layerId` format is non-standard.** Same as other widget types -- the `layerId` value (e.g., `"19b8eed9f02-layer-25"`) is not a simple integer. It must be extracted from the web map or copied from an existing working dashboard.

9. **`datasets[0].name` must be `"main"`.** Same as all other widget types -- the primary dataset must be named exactly `"main"`.

10. **`itemId` is the web map, not the feature service.** Same as other widget types -- `dataSource.itemId` points to the web map item, not the feature service or feature layer item.

11. **`legend.body` uses raw esriTS, not chartText.** Same as the serial chart -- the legend body is a direct esriTS object without the chartText wrapper. However, the pie chart legend esriTS includes a `font.size` property (value `11`) not observed in the serial chart legend.

12. **Tick line alpha can be fractional.** The observed tick `lineSymbol.color` uses `[214, 214, 214, 127.5]` where the alpha value is `127.5` (not a whole number). This is valid and represents approximately 50% opacity. Standard RGBA uses 0-255 integers, but the dashboard JSON accepts fractional alpha values.

13. **`sliceGrouping.sliceId` must be `"__other-slice__"`.** This is a reserved identifier string. Do not change it. It identifies the combined "Other" slice in the chart engine.

14. **Color arrays are RGBA with 0-255 range.** All color values use `[R, G, B, A]` format where each component is 0-255. Alpha `255` is fully opaque, `0` is fully transparent. This applies to `uniqueValueInfos[].symbol.color`, `fillSymbol.color`, `ticks.lineSymbol.color`, and `sliceGrouping.fillSymbol.color`.

15. **Outline width of 0 hides slice borders.** The skeleton sets `outline.width: 0` on all slice symbols, meaning no visible borders between slices. To add visible slice borders, increase this value and optionally set an `outline.color`.

16. **`actionMode` uses `"monoSelection"` by default.** Unlike the serial chart which defaults to `"multiSelection"`, the pie chart defaults to `"monoSelection"` (only one slice can be selected at a time for filtering/actions). This is likely because pie charts are less suited to multi-select interactions.

17. **No `ratioFormat` property.** Unlike the indicator widget which has `valueFormat`, `percentageFormat`, and `ratioFormat`, the pie chart only has `valueFormat` and `percentageFormat`. There is no ratio concept for pie charts.

18. **No `labelFormat`, `category`, `parseDates`, or `minPeriod` properties.** Unlike the serial chart which has these properties for axis label formatting and date parsing, the pie chart does not use them. These are axis-related concepts that do not apply to pie charts.
