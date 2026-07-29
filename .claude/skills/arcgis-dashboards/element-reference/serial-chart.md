# Serial Chart

**Widget type:** `serialChartWidget`

Displays data as a chart with a category axis (X) and a value axis (Y). Supports line, bar, and area series types. Commonly used for time-series data (e.g., inspections over time) or categorical comparisons. The chart engine uses a versioned `chartConfig` object that contains axes, series, legend, and cursor configuration.

---

## Minimal JSON

Captured from serial chart skeleton snapshot (item `76d584ab867347e7bfb7b74e68936db3`). This example shows a single line series with temporal binning, grouped by a date field.

```json
{
  "id": "fb1b0b6f-e05b-4e13-a099-d7009a615d1d",
  "name": "Serial chart (1)",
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
        "DateofInspection"
      ],
      "orderByFields": [
        "DateofInspection ASC"
      ],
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
  "actionMode": "multiSelection",
  "categoryType": "groupByValues",
  "type": "serialChartWidget",
  "valueFormat": {
    "name": "value",
    "prefix": true,
    "style": "decimal",
    "useGrouping": true,
    "maximumFractionDigits": 1
  },
  "labelFormat": {
    "name": "label",
    "prefix": true,
    "style": "decimal",
    "useGrouping": true,
    "maximumFractionDigits": 1
  },
  "category": {
    "labelOverrides": [],
    "nullLabel": "null",
    "blankLabel": "blank"
  },
  "parseDates": true,
  "minPeriod": "MM",
  "categoryAxisLabelsBehavior": "hide",
  "chartConfig": {
    "version": "24.4.0",
    "type": "chart",
    "orderOptions": {},
    "colorMatch": false,
    "axes": [
      {
        "type": "chartAxis",
        "visible": true,
        "title": {
          "type": "chartText",
          "visible": true,
          "content": {
            "type": "esriTS",
            "angle": 0,
            "font": {
              "family": "inherit",
              "style": "normal",
              "weight": "bold"
            }
          }
        },
        "valueFormat": {
          "type": "date",
          "intlOptions": {},
          "formatPerDateTimeUnit": {
            "year": {
              "year": "numeric"
            },
            "month": {
              "month": "short"
            },
            "day": {
              "day": "numeric",
              "month": "short"
            },
            "hour": {
              "minute": "2-digit",
              "hour": "2-digit",
              "hour12": false
            },
            "minute": {
              "minute": "2-digit",
              "hour": "2-digit",
              "hour12": false
            },
            "second": {
              "second": "2-digit",
              "minute": "2-digit",
              "hour": "2-digit",
              "hour12": false
            }
          }
        },
        "lineSymbol": {
          "type": "esriSLS",
          "style": "esriSLSSolid",
          "width": 1
        },
        "labels": {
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
        "grid": {
          "type": "esriSLS",
          "style": "esriSLSSolid",
          "width": 1
        },
        "guides": [],
        "scrollbar": {
          "width": 15,
          "gripSize": 22
        },
        "tickSpacing": 70
      },
      {
        "type": "chartAxis",
        "visible": true,
        "title": {
          "type": "chartText",
          "visible": true,
          "content": {
            "type": "esriTS",
            "angle": 270,
            "font": {
              "family": "inherit",
              "style": "normal",
              "weight": "bold"
            }
          }
        },
        "valueFormat": {
          "type": "number",
          "intlOptions": {
            "style": "decimal",
            "notation": "standard",
            "minimumFractionDigits": 0,
            "maximumFractionDigits": 1
          }
        },
        "lineSymbol": {
          "type": "esriSLS",
          "style": "esriSLSSolid",
          "width": 1
        },
        "labels": {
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
        "grid": {
          "type": "esriSLS",
          "style": "esriSLSSolid",
          "width": 1
        },
        "guides": [],
        "buffer": true
      }
    ],
    "series": [
      {
        "type": "lineSeries",
        "id": "COUNT_OBJECTID",
        "name": "groupByValues",
        "x": "DateofInspection",
        "dataLabels": {
          "type": "chartText",
          "visible": false,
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
        "y": "COUNT_OBJECTID",
        "binTemporalData": true,
        "temporalBinning": {
          "size": 1,
          "unit": "months",
          "nullPolicy": "interpolate"
        },
        "lineSmoothed": false,
        "lineSymbol": {
          "type": "esriSLS",
          "style": "esriSLSSolid",
          "color": [20, 158, 206, 255],
          "width": 1
        },
        "markerVisible": true,
        "markerSymbol": {
          "type": "esriSMS",
          "style": "esriSMSCircle",
          "color": [20, 158, 206, 255],
          "size": 8,
          "outline": {
            "type": "esriSLS",
            "style": "esriSLSSolid",
            "color": [20, 158, 206, 255]
          }
        },
        "showArea": true,
        "areaColor": [20, 158, 206, 0],
        "connectLines": true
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
          "style": "normal",
          "weight": "normal"
        }
      },
      "position": "bottom"
    },
    "horizontalAxisLabelsBehavior": "hide",
    "cursorCrosshair": {
      "type": "cursorCrosshair",
      "verticalLineVisible": true
    },
    "stackedType": "sideBySide"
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
| `type` | string | Yes | Must be `"serialChartWidget"`. |
| `showLastUpdate` | boolean | No | Whether to show the timestamp of the last data refresh. Default `false`. |
| `datasets` | array | Yes | Array of dataset objects supplying data to the chart. See [Data Binding Patterns](#data-binding-patterns). |
| `actionMode` | string | No | How user selections behave. Known values: `"multiSelection"`, `"singleSelection"`, `"none"`. |
| `categoryType` | string | Yes | How category values are determined. Known values: `"groupByValues"` (categories come from groupByFields), `"features"` (each feature is a category). |
| `valueFormat` | object | No | Number formatting for value axis labels in the widget (distinct from the axis-level valueFormat in chartConfig). See [Number Format Objects](#number-format-objects). |
| `labelFormat` | object | No | Number formatting for data labels on the chart. Same structure as `valueFormat`. |
| `category` | object | No | Category axis configuration for label overrides and null/blank handling. See [category Object](#category-object). |
| `parseDates` | boolean | No | Whether to parse the category field as dates. Set `true` when the X-axis represents a date/time field. Enables the chart's date-aware rendering and temporal binning. |
| `minPeriod` | string | Conditional | Minimum date resolution when `parseDates` is `true`. Uses date format codes (see [Date Resolution Codes](#date-resolution-codes)). |
| `categoryAxisLabelsBehavior` | string | No | How to handle overlapping axis labels. Known values: `"hide"` (hide overlapping labels), `"stagger"`, `"rotate"`. |
| `noDataState` | object | No | Display settings when dataset returns no data. See [State Objects](#state-objects). |
| `noFilterState` | object | No | Display settings when no filter is applied (if the chart requires a filter). |
| `chartConfig` | object | Yes | The full chart rendering configuration. Contains axes, series, legend, cursor, and stacking settings. See [chartConfig Object](#chartconfig-object). |

### category Object

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `labelOverrides` | array | No | Array of label override objects to rename specific category values on the axis. Empty array `[]` means no overrides. |
| `nullLabel` | string | No | Text to display for null category values. Default `"null"`. |
| `blankLabel` | string | No | Text to display for blank/empty category values. Default `"blank"`. |

### Number Format Objects

Both `valueFormat` and `labelFormat` share this structure:

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `name` | string | Yes | Identifier for the format: `"value"` or `"label"`. |
| `prefix` | boolean | No | Whether to show a number prefix (e.g., SI unit prefix like k, M). |
| `style` | string | Yes | Number style. Known values: `"decimal"`, `"percent"`. |
| `useGrouping` | boolean | No | Whether to use thousands separators (commas). Default `true`. |
| `maximumFractionDigits` | number | No | Maximum decimal places to display. |

### State Objects

`noDataState` and `noFilterState` share this structure:

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `verticalAlignment` | string | No | Vertical alignment of content. Known values: `"middle"`, `"top"`, `"bottom"`. |
| `showTopCaption` | boolean | No | Whether to show the top caption text in this state. |
| `showBottomCaption` | boolean | No | Whether to show the bottom caption text in this state. |

### Date Resolution Codes

The `minPeriod` property uses compact date format strings:

| Code | Resolution |
|------|-----------|
| `"ss"` | Seconds |
| `"mm"` | Minutes |
| `"hh"` | Hours |
| `"DD"` | Days |
| `"MM"` | Months |
| `"YYYY"` | Years |

---

## chartConfig Object

The `chartConfig` object is the core rendering engine configuration. It uses its own versioning scheme (observed: `"24.4.0"`).

### Top-Level chartConfig Properties

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `version` | string | Yes | Chart engine version string. Observed: `"24.4.0"`. |
| `type` | string | Yes | Must be `"chart"`. |
| `orderOptions` | object | No | Ordering configuration. Empty object `{}` means default ordering. |
| `colorMatch` | boolean | No | Whether to match colors to specific category values. Default `false`. |
| `axes` | array | Yes | Array of two axis objects: index 0 is the category (X) axis, index 1 is the value (Y) axis. See [Axis Objects](#axis-objects). |
| `series` | array | Yes | Array of series objects defining each data series on the chart. See [Series Objects](#series-objects). |
| `legend` | object | No | Legend display configuration. See [Legend Object](#legend-object). |
| `horizontalAxisLabelsBehavior` | string | No | Duplicate of the top-level `categoryAxisLabelsBehavior`. Known values: `"hide"`, `"stagger"`, `"rotate"`. |
| `cursorCrosshair` | object | No | Cursor crosshair configuration for hover interactions. See [Cursor Crosshair](#cursor-crosshair). |
| `stackedType` | string | No | How multiple series are stacked. Known values: `"sideBySide"` (no stacking), `"stacked"`, `"stacked100"` (percentage stacking). |

### Axis Objects

The `axes` array always has two entries. Index 0 is the category (X) axis; index 1 is the value (Y) axis.

#### Common Axis Properties

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"chartAxis"`. |
| `visible` | boolean | No | Whether the axis is visible. Default `true`. |
| `title` | object | No | Axis title configuration. See [chartText Object](#charttext-object). |
| `valueFormat` | object | No | How axis tick values are formatted. Structure differs by axis type (see below). |
| `lineSymbol` | object | No | Line symbol for the axis line itself. See [Line Symbol (esriSLS)](#line-symbol-esrisls). |
| `labels` | object | No | Tick label text configuration. See [chartText Object](#charttext-object). |
| `grid` | object | No | Gridline symbol. See [Line Symbol (esriSLS)](#line-symbol-esrisls). |
| `guides` | array | No | Array of guide line/band objects. Empty `[]` means no guides. |

#### Category Axis (Index 0) Additional Properties

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `scrollbar` | object | No | Scrollbar settings for when data exceeds visible range. |
| `scrollbar.width` | number | No | Scrollbar width in pixels. Default `15`. |
| `scrollbar.gripSize` | number | No | Size of the scrollbar grip handle in pixels. Default `22`. |
| `tickSpacing` | number | No | Minimum spacing between tick marks in pixels. Default `70`. |

#### Value Axis (Index 1) Additional Properties

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `buffer` | boolean | No | Whether to add buffer space above the highest data point. Default `true`. |

#### Axis valueFormat -- Date Type (Category Axis)

When the category axis represents dates (`parseDates: true`):

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"date"`. |
| `intlOptions` | object | No | Intl.DateTimeFormat options. Usually empty `{}` when `formatPerDateTimeUnit` is used. |
| `formatPerDateTimeUnit` | object | No | Per-resolution date format overrides. Keys: `"year"`, `"month"`, `"day"`, `"hour"`, `"minute"`, `"second"`. Each value is an Intl.DateTimeFormat options object. |

The `formatPerDateTimeUnit` entries observed in the skeleton:

| Unit Key | Properties | Example Output |
|----------|-----------|----------------|
| `year` | `{ "year": "numeric" }` | "2024" |
| `month` | `{ "month": "short" }` | "Jan" |
| `day` | `{ "day": "numeric", "month": "short" }` | "Jan 15" |
| `hour` | `{ "minute": "2-digit", "hour": "2-digit", "hour12": false }` | "14:30" |
| `minute` | `{ "minute": "2-digit", "hour": "2-digit", "hour12": false }` | "14:30" |
| `second` | `{ "second": "2-digit", "minute": "2-digit", "hour": "2-digit", "hour12": false }` | "14:30:45" |

#### Axis valueFormat -- Number Type (Value Axis)

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"number"`. |
| `intlOptions` | object | No | Intl.NumberFormat options for tick labels. |
| `intlOptions.style` | string | No | Number style: `"decimal"`, `"percent"`, `"currency"`. |
| `intlOptions.notation` | string | No | Notation style: `"standard"`, `"compact"`, `"scientific"`, `"engineering"`. |
| `intlOptions.minimumFractionDigits` | number | No | Minimum decimal places. |
| `intlOptions.maximumFractionDigits` | number | No | Maximum decimal places. |

### chartText Object

Used for axis titles, axis labels, data labels, and legend body text.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"chartText"`. |
| `visible` | boolean | No | Whether the text element is visible. |
| `content` | object | Yes | Text symbol configuration. See [esriTS Object](#esrits-object). |

### esriTS Object

The Esri Text Symbol object used throughout chartConfig.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"esriTS"`. |
| `angle` | number | No | Text rotation angle in degrees. `0` = horizontal, `270` = vertical (used for Y-axis title). |
| `font` | object | Yes | Font configuration. |
| `font.family` | string | No | Font family. `"inherit"` uses the dashboard theme font. |
| `font.style` | string | No | Font style: `"normal"`, `"italic"`. |
| `font.weight` | string | No | Font weight: `"normal"`, `"bold"`. |

### Line Symbol (esriSLS)

Used for axis lines, gridlines, and series line rendering.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"esriSLS"`. |
| `style` | string | Yes | Line style: `"esriSLSSolid"`, `"esriSLSDash"`, `"esriSLSDot"`, `"esriSLSDashDot"`, `"esriSLSNull"`. |
| `color` | array | No | RGBA color array `[R, G, B, A]`. Each value 0-255. Present on series lines; may be absent on axis/grid lines (inherits theme). |
| `width` | number | No | Line width in pixels. |

### Marker Symbol (esriSMS)

Used for data point markers on line series.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"esriSMS"`. |
| `style` | string | Yes | Marker style: `"esriSMSCircle"`, `"esriSMSSquare"`, `"esriSMSDiamond"`, `"esriSMSCross"`, `"esriSMSX"`. |
| `color` | array | Yes | RGBA color array `[R, G, B, A]`. |
| `size` | number | Yes | Marker size in pixels. |
| `outline` | object | No | Outline symbol (esriSLS) around the marker. |

### Series Objects

Each entry in `chartConfig.series` defines one data series on the chart. The `type` property determines which additional properties are available.

#### Common Series Properties

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Series type: `"lineSeries"`, `"barSeries"`, `"columnSeries"`. |
| `id` | string | Yes | Series identifier. Typically matches the `outStatisticFieldName` from the dataset (e.g., `"COUNT_OBJECTID"`). |
| `name` | string | Yes | Display name for the series. For group-by charts, this is `"groupByValues"`. |
| `x` | string | Yes | Field name for the category (X) axis. Must match a field in `groupByFields` or a data field. |
| `y` | string | Yes | Field name for the value (Y) axis. Must match the `outStatisticFieldName` from `statisticDefinitions`. |
| `dataLabels` | object | No | Data label configuration. See [chartText Object](#charttext-object). |
| `dataTooltipVisible` | boolean | No | Whether to show tooltips on hover. Default `true`. |
| `dataTooltipReverseColor` | boolean | No | Whether to reverse tooltip text/background colors. Default `true`. |

#### lineSeries Properties

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `binTemporalData` | boolean | No | Whether to bin temporal data into regular intervals. Only relevant when `parseDates` is `true`. |
| `temporalBinning` | object | Conditional | Required when `binTemporalData` is `true`. See [temporalBinning Object](#temporalbinning-object). |
| `lineSmoothed` | boolean | No | Whether to smooth the line (spline interpolation). Default `false`. |
| `lineSymbol` | object | Yes | Line rendering symbol. See [Line Symbol (esriSLS)](#line-symbol-esrisls). |
| `markerVisible` | boolean | No | Whether to show data point markers. Default `true`. |
| `markerSymbol` | object | Conditional | Marker configuration. Required when `markerVisible` is `true`. See [Marker Symbol (esriSMS)](#marker-symbol-esrisms). |
| `showArea` | boolean | No | Whether to show a filled area beneath the line (area chart). Default `true`. |
| `areaColor` | array | No | RGBA color for the area fill. Note: alpha of `0` makes the area transparent (line chart only). `[R, G, B, A]`. |
| `connectLines` | boolean | No | Whether to connect lines across null/missing values. Default `true`. |

#### temporalBinning Object

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `size` | number | Yes | Number of units per bin (e.g., `1` for 1-month bins). |
| `unit` | string | Yes | Time unit: `"seconds"`, `"minutes"`, `"hours"`, `"days"`, `"months"`, `"years"`. |
| `nullPolicy` | string | No | How to handle bins with no data. Known values: `"interpolate"` (fill gaps by interpolation), `"zero"` (treat as zero), `"skip"` (leave gap). |

### Legend Object

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"chartLegend"`. |
| `visible` | boolean | No | Whether the legend is shown. Default `false` for single-series charts. |
| `body` | object | No | Legend text symbol (esriTS object, not wrapped in chartText). |
| `position` | string | No | Legend position: `"bottom"`, `"top"`, `"left"`, `"right"`. |

### Cursor Crosshair

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"cursorCrosshair"`. |
| `verticalLineVisible` | boolean | No | Whether to show a vertical crosshair line on hover. Default `true`. |

---

## Data Binding Patterns

### datasets Array

The serial chart expects exactly one dataset in the `datasets` array, similar to the indicator widget.

```json
"datasets": [
  {
    "type": "serviceDataset",
    "name": "main",
    "dataSource": { ... },
    "groupByFields": ["DateofInspection"],
    "orderByFields": ["DateofInspection ASC"],
    "statisticDefinitions": [ ... ],
    ...
  }
]
```

### Key Differences from Indicator Dataset

Unlike the indicator widget (which uses empty `groupByFields` and `orderByFields`), the serial chart **requires** these to be populated:

| Property | Indicator Usage | Serial Chart Usage |
|----------|----------------|-------------------|
| `groupByFields` | Empty `[]` | Contains the category field (e.g., `["DateofInspection"]`) |
| `orderByFields` | Empty `[]` | Contains sort order for the category (e.g., `["DateofInspection ASC"]`) |
| `statisticDefinitions` | Aggregation for single value | Aggregation applied per group-by bucket |

### serviceDataset

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"serviceDataset"`. |
| `name` | string | Yes | Must be `"main"` for the primary dataset. |
| `dataSource` | object | Yes | Identifies the data source. See [layerDataSource](#layerdatasource). |
| `groupByFields` | array | Yes | Fields to group by. Defines the category axis values. At least one field required for `categoryType: "groupByValues"`. |
| `orderByFields` | array | No | Fields to order by, with direction. Format: `"FieldName ASC"` or `"FieldName DESC"`. |
| `statisticDefinitions` | array | Yes | Defines the aggregation(s) applied to each group. |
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

Each entry defines one aggregation applied per group-by bucket:

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `onStatisticField` | string | Yes | The field name to aggregate. |
| `statisticType` | string | Yes | Aggregation type: `"count"`, `"sum"`, `"avg"`, `"min"`, `"max"`, `"stddev"`, `"var"`. |
| `outStatisticFieldName` | string | Yes | Alias for the result. Convention: `STATTYPE_FIELDNAME` (e.g., `"COUNT_OBJECTID"`). Must match the series `id` and `y` properties in `chartConfig.series`. |

### How Categories, Series, and Axes Connect

The data flow through the serial chart has several linkage points that must be consistent:

```
dataset.groupByFields[0]  -->  series.x  -->  category axis (axes[0])
dataset.statisticDefinitions[0].outStatisticFieldName  -->  series.id  -->  series.y  -->  value axis (axes[1])
```

1. `groupByFields[0]` defines the category field (e.g., `"DateofInspection"`)
2. `series[0].x` must reference that same field name
3. `statisticDefinitions[0].outStatisticFieldName` (e.g., `"COUNT_OBJECTID"`) must match `series[0].id` AND `series[0].y`
4. `orderByFields` should sort by the category field to ensure proper axis ordering

---

## Substitution Points

When reusing this serial chart JSON as a template, replace these values:

| Property Path | What to Change | Notes |
|---------------|----------------|-------|
| `id` | Generate a new UUID v4 | Must be unique across the entire dashboard and match the layout element ID |
| `name` | Set a descriptive name | Shown in the element list; used by actions/selectors |
| `datasets[0].dataSource.itemId` | Target web map item ID | The ArcGIS Online item ID of the web map |
| `datasets[0].dataSource.layerId` | Target layer ID | Must match the layer ID within the web map (see [Gotchas](#gotchas)) |
| `datasets[0].groupByFields[0]` | Category field name | The field that defines X-axis categories (e.g., a date field or text field) |
| `datasets[0].orderByFields[0]` | Sort expression | Must reference the same category field with direction, e.g., `"FieldName ASC"` |
| `datasets[0].statisticDefinitions[0].onStatisticField` | Target field name | The field to aggregate per category |
| `datasets[0].statisticDefinitions[0].statisticType` | Desired aggregation | `"count"`, `"sum"`, `"avg"`, `"min"`, `"max"` |
| `datasets[0].statisticDefinitions[0].outStatisticFieldName` | Update alias to match | Convention: `STATTYPE_FIELDNAME`. Must also update `series[0].id` and `series[0].y` |
| `chartConfig.series[0].x` | Category field name | Must match `groupByFields[0]` |
| `chartConfig.series[0].y` | Statistic alias | Must match `outStatisticFieldName` |
| `chartConfig.series[0].id` | Statistic alias | Must match `outStatisticFieldName` |
| `chartConfig.series[0].lineSymbol.color` | Series color | RGBA array, e.g., `[20, 158, 206, 255]` |
| `chartConfig.series[0].markerSymbol.color` | Marker color | Should match `lineSymbol.color` |
| `chartConfig.series[0].markerSymbol.outline.color` | Marker outline color | Should match `lineSymbol.color` |
| `parseDates` | `true` or `false` | Set `true` only if the category field is a date/time field |
| `minPeriod` | Date resolution code | Only relevant when `parseDates` is `true`. E.g., `"MM"` for monthly, `"DD"` for daily |
| `chartConfig.series[0].temporalBinning.unit` | Binning unit | Must align with `minPeriod` (e.g., `"months"` for `"MM"`) |

---

## Configuration Variations

> Placeholder for future experiments. Planned areas to capture:

### Multiple Series (TODO)

When multiple `statisticDefinitions` are defined and multiple series entries exist in `chartConfig.series`, each series gets its own `id`, `y`, color, and marker configuration. The `legend.visible` should be set to `true` for multi-series charts so the user can distinguish series.

### Bar/Column Series (TODO)

When `chartConfig.series[0].type` is `"barSeries"` or `"columnSeries"` instead of `"lineSeries"`, the series object will have different properties (fill color, border, bar width) instead of the line-specific properties (`lineSmoothed`, `lineSymbol`, `markerVisible`, `markerSymbol`, `showArea`, `areaColor`, `connectLines`). Capture the JSON when a bar chart is configured.

### Stacked Charts (TODO)

When `chartConfig.stackedType` is `"stacked"` or `"stacked100"`, multiple series are rendered stacked on top of each other. Capture the JSON to document how series ordering and stacking interact.

### Area Chart (TODO)

When `showArea` is `true` and `areaColor` has a non-zero alpha value (e.g., `[20, 158, 206, 128]`), the line series renders as an area chart. The current skeleton has `areaColor` alpha set to `0` (transparent), effectively making it a line-only chart. Capture the JSON with a visible area fill.

### Non-Date Category Axis (TODO)

When `parseDates` is `false` and the category field is a text or numeric field, the axis `valueFormat` in `axes[0]` will be of type `"number"` or absent. The `minPeriod`, `temporalBinning`, and `binTemporalData` properties become irrelevant. Capture the JSON for a categorical (non-temporal) serial chart.

### Custom Axis Titles and Guides (TODO)

Axis titles can include custom text content (not just the default empty string). Guides can add reference lines or bands at specific values. Capture JSON examples showing configured axis titles and guide lines.

---

## Gotchas

1. **`layerId` format is non-standard.** Same as the indicator widget -- the `layerId` value `"19b8eed9f02-layer-25"` is not a simple integer. It must be extracted from the web map or copied from an existing working dashboard.

2. **`datasets[0].name` must be `"main"`.** Same as the indicator widget -- the primary dataset must be named exactly `"main"`.

3. **`outStatisticFieldName` must match in three places.** The statistic alias defined in `datasets[0].statisticDefinitions[0].outStatisticFieldName` must match `chartConfig.series[0].id` AND `chartConfig.series[0].y`. If any of these three are inconsistent, the chart will render with no data and no error.

4. **`series[0].x` must match `groupByFields[0]`.** The category field reference in the series must exactly match the field name in `groupByFields`. Case matters.

5. **`parseDates` affects axis rendering significantly.** When `true`, the chart engine interprets the category field as temporal data and applies date-aware formatting, binning, and spacing. When `false`, values are treated as plain categories. Setting this incorrectly (e.g., `true` for a text field) will cause rendering failures.

6. **`minPeriod` uses uppercase codes for months/years.** `"MM"` is months, `"mm"` would be minutes. `"DD"` is days, `"YYYY"` is years. These are not the same as standard date format strings -- mixing up case will produce wrong temporal resolution.

7. **`areaColor` alpha of 0 makes a line chart.** In the skeleton, `showArea` is `true` but `areaColor` is `[20, 158, 206, 0]` where the last value (alpha) is `0` (fully transparent). This effectively hides the area fill, making it look like a pure line chart even though area rendering is technically enabled.

8. **`itemId` is the web map, not the feature service.** Same as the indicator widget -- `dataSource.itemId` points to the web map item, not the feature service or feature layer item.

9. **Category axis is axes[0], value axis is axes[1].** The order in the `axes` array matters. The first axis is always the category (horizontal/X) axis, the second is always the value (vertical/Y) axis. Their `valueFormat.type` will differ accordingly (`"date"` or category-type for index 0, `"number"` for index 1).

10. **Y-axis title angle is 270, not 90.** The value axis title is rotated 270 degrees (counterclockwise) to read bottom-to-top along the left side of the chart. Using 90 degrees would render it top-to-bottom.

11. **`temporalBinning.unit` uses plural lowercase strings.** The unit values are `"months"`, `"days"`, `"years"`, `"hours"`, `"minutes"`, `"seconds"` -- all lowercase and plural. This differs from the `minPeriod` code format.

12. **`horizontalAxisLabelsBehavior` appears at two levels.** It exists both as a top-level widget property (`categoryAxisLabelsBehavior`) and inside `chartConfig` (`horizontalAxisLabelsBehavior`). Both were set to `"hide"` in the skeleton. It is unclear if they must match or if one takes precedence. When in doubt, set both to the same value.

13. **Color arrays are RGBA with 0-255 range.** All color values use `[R, G, B, A]` format where each component is 0-255. Alpha `255` is fully opaque, `0` is fully transparent. This applies to `lineSymbol.color`, `markerSymbol.color`, and `areaColor`.

14. **`legend.body` uses raw esriTS, not chartText.** Unlike axis labels and data labels which wrap esriTS in a `chartText` object, the legend body is a direct esriTS object without the chartText wrapper. Do not add the `"type": "chartText"` wrapper here.
