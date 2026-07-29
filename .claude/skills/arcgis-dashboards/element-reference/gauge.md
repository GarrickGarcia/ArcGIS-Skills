# Gauge

**Widget type:** `gaugeWidget`

Displays a single numeric value on a curved gauge arc, showing progress toward a target range defined by minimum and maximum bounds. The gauge renders as a partial circle (arc) with a colored fill representing the current value's position between min and max. Supports optional needle display, axis tick marks, and color threshold bands.

---

## Minimal JSON

Captured from gauge-skeleton snapshot (item `76d584ab867347e7bfb7b74e68936db3`).

```json
{
  "id": "ebf73c21-2789-4926-a95a-5f6b0093dff0",
  "name": "Gauge (1)",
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
      "type": "staticDataset",
      "name": "min",
      "data": 0
    },
    {
      "type": "staticDataset",
      "name": "max",
      "data": 100
    },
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
  "type": "gaugeWidget",
  "chartConfig": {
    "version": "24.4.0",
    "type": "chart",
    "orderOptions": {},
    "subType": "statisticGauge",
    "innerRadius": 75,
    "startAngle": -210,
    "endAngle": 30,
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
          "width": 0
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
        "guides": [
          {
            "type": "chartGuide",
            "tooltipReverseColor": true,
            "above": false,
            "start": "0%",
            "end": "100%",
            "style": {
              "type": "esriSFS",
              "style": "esriSFSSolid",
              "color": [214, 214, 214, 255]
            },
            "name": "background",
            "visible": true
          },
          {
            "type": "chartGuide",
            "tooltipReverseColor": true,
            "above": false,
            "start": "0%",
            "style": {
              "type": "esriSFS",
              "style": "esriSFSSolid",
              "color": [20, 158, 206, 255]
            },
            "name": "value",
            "visible": true
          }
        ],
        "innerLabel": {
          "type": "chartText",
          "visible": true,
          "content": {
            "type": "esriTS",
            "angle": 0,
            "font": {
              "family": "inherit",
              "style": "normal",
              "weight": "normal"
            },
            "verticalAlignment": "middle"
          }
        },
        "needle": {
          "type": "gaugeNeedle",
          "visible": false,
          "startWidth": 8,
          "endWidth": 1,
          "innerRadius": 0,
          "symbol": {
            "type": "esriSFS",
            "style": "esriSFSSolid"
          }
        },
        "ticks": {
          "type": "gaugeAxisTick",
          "visible": false
        },
        "onlyShowFirstAndLastLabels": true
      }
    ],
    "series": [
      {
        "type": "gaugeSeries",
        "id": "main",
        "name": "main",
        "x": "COUNT_OBJECTID",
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
        "dataTooltipReverseColor": true
      }
    ]
  },
  "valueType": "statistic",
  "style": "progress",
  "displayAsPercentage": false,
  "valueFormat": {
    "name": "value",
    "prefix": true,
    "style": "decimal",
    "useGrouping": true,
    "maximumFractionDigits": 1
  },
  "noValueState": {
    "verticalAlignment": "middle",
    "showTopCaption": true,
    "showBottomCaption": true
  },
  "colorThresholds": []
}
```

---

## Properties Reference

### Top-Level Properties

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string (UUID) | Yes | Unique identifier for the widget. Must be unique across the entire dashboard. |
| `name` | string | Yes | Display name shown in the element list and used for actions/selectors. |
| `type` | string | Yes | Must be `"gaugeWidget"`. |
| `showLastUpdate` | boolean | No | Whether to show the timestamp of the last data refresh. Default `false`. |
| `datasets` | array | Yes | Array of three dataset objects: `min`, `max`, and `main`. See [Data Binding Patterns](#data-binding-patterns). |
| `chartConfig` | object | Yes | The full chart rendering configuration. See [chartConfig](#chartconfig). |
| `valueType` | string | Yes | How the value is obtained. `"statistic"` = aggregation query, `"feature"` = single feature attribute. |
| `style` | string | Yes | Gauge visual style. Known values: `"progress"` (arc fill), `"meter"` (needle-based). |
| `displayAsPercentage` | boolean | No | When `true`, the inner label shows the value as a percentage of the max. Default `false`. |
| `valueFormat` | object | No | Number formatting for the primary value. See [Number Format Object](#number-format-object). |
| `colorThresholds` | array | No | Array of color threshold objects that define color bands on the gauge arc. Default `[]` (no thresholds). |
| `noDataState` | object | No | Display settings when dataset returns no data. See [State Objects](#state-objects). |
| `noFilterState` | object | No | Display settings when no filter is applied. |
| `noValueState` | object | No | Display settings when the calculated value is null/undefined. |

### chartConfig

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `version` | string | Yes | Chart library version. Observed value: `"24.4.0"`. |
| `type` | string | Yes | Must be `"chart"`. |
| `orderOptions` | object | No | Ordering configuration. Observed as empty `{}`. |
| `subType` | string | Yes | Chart subtype. Must be `"statisticGauge"` for statistic-driven gauges. |
| `innerRadius` | number | Yes | Inner radius of the gauge arc as a percentage (0-100). `75` produces a thick donut; higher values produce thinner arcs. |
| `startAngle` | number | Yes | Start angle of the arc in degrees. Default `-210` (lower left). |
| `endAngle` | number | Yes | End angle of the arc in degrees. Default `30` (lower right). Together with `startAngle`, defines a 240-degree arc open at the bottom. |
| `axes` | array | Yes | Array containing a single axis object. See [Axis Object](#axis-object). |
| `series` | array | Yes | Array containing a single series object. See [Series Object](#series-object). |

### Axis Object

The gauge has a single axis object within `chartConfig.axes[0]`.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"chartAxis"`. |
| `visible` | boolean | No | Whether the axis is visible. Default `true`. |
| `title` | object | No | Axis title text configuration (chartText object). |
| `valueFormat` | object | No | Number formatting for axis labels. Uses `intlOptions` with `style`, `notation`, `minimumFractionDigits`, `maximumFractionDigits`. |
| `lineSymbol` | object | No | Line symbol for the axis outline. Width `0` hides the axis line. |
| `labels` | object | No | Axis label text configuration (chartText object). |
| `guides` | array | Yes | Array of guide objects that render the gauge arc bands. See [Guides](#guides). |
| `innerLabel` | object | No | Configuration for the label displayed inside the gauge arc (the numeric value). See [Inner Label](#inner-label). |
| `needle` | object | No | Needle configuration. See [Needle](#needle). |
| `ticks` | object | No | Tick mark configuration. See [Ticks](#ticks). |
| `onlyShowFirstAndLastLabels` | boolean | No | When `true`, only the min and max labels are shown on the arc. Default `true`. |

### Guides

The `guides` array within the axis defines the visual arc bands. The default gauge has two guides:

**Background guide** (the gray track):

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"chartGuide"`. |
| `name` | string | Yes | `"background"` for the track behind the value fill. |
| `visible` | boolean | No | Whether this guide is rendered. |
| `tooltipReverseColor` | boolean | No | Whether tooltip text color is reversed against the guide color. |
| `above` | boolean | No | Z-ordering. `false` renders below other elements. |
| `start` | string | Yes | Start position as a percentage string. `"0%"` = minimum. |
| `end` | string | Yes | End position as a percentage string. `"100%"` = maximum. |
| `style` | object | Yes | Fill symbol (esriSFS). Color `[214, 214, 214, 255]` is the default gray. |

**Value guide** (the colored fill):

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"chartGuide"`. |
| `name` | string | Yes | `"value"` for the dynamic fill representing the current value. |
| `visible` | boolean | No | Whether this guide is rendered. |
| `tooltipReverseColor` | boolean | No | Whether tooltip text color is reversed. |
| `above` | boolean | No | Z-ordering. |
| `start` | string | Yes | Start position. `"0%"` = minimum. |
| `end` | string | Absent | Not present on the value guide -- the end is dynamically computed from the data value. |
| `style` | object | Yes | Fill symbol (esriSFS). Color `[20, 158, 206, 255]` is the default blue. |

### Inner Label

The `innerLabel` controls the numeric value displayed in the center of the gauge arc.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"chartText"`. |
| `visible` | boolean | No | Whether the inner label is displayed. Default `true`. |
| `content` | object | Yes | Text symbol (esriTS). Includes `font` and `verticalAlignment` properties. |
| `content.verticalAlignment` | string | No | Vertical alignment within the arc center. Known value: `"middle"`. |

### Needle

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"gaugeNeedle"`. |
| `visible` | boolean | No | Whether the needle is displayed. Default `false` for progress style. |
| `startWidth` | number | No | Width of the needle at its base (in pixels). Default `8`. |
| `endWidth` | number | No | Width of the needle at its tip (in pixels). Default `1`. |
| `innerRadius` | number | No | How far from the center the needle starts. `0` starts at center. |
| `symbol` | object | No | Fill symbol for the needle (esriSFS). |

### Ticks

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"gaugeAxisTick"`. |
| `visible` | boolean | No | Whether tick marks are displayed along the arc. Default `false`. |

### Series Object

The gauge has a single series in `chartConfig.series[0]`.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"gaugeSeries"`. |
| `id` | string | Yes | Series identifier. Must be `"main"`. |
| `name` | string | Yes | Series name. Must be `"main"`. |
| `x` | string | Yes | The statistic field name to bind. Must match `outStatisticFieldName` from the dataset (e.g., `"COUNT_OBJECTID"`). |
| `dataLabels` | object | No | Data label text configuration. |
| `dataTooltipVisible` | boolean | No | Whether tooltips appear on hover. Default `true`. |
| `dataTooltipReverseColor` | boolean | No | Whether tooltip text color is reversed. Default `true`. |

### Number Format Object

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `name` | string | Yes | Identifier for the format. Must be `"value"`. |
| `prefix` | boolean | No | Whether to show a prefix (e.g., +/- sign). |
| `style` | string | Yes | Number style: `"decimal"` or `"percent"`. |
| `useGrouping` | boolean | No | Whether to use thousands separators. Default `true`. |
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

### datasets Array -- Three-Dataset Pattern

Unlike most dashboard widgets that use a single `"main"` dataset, the gauge requires **three** datasets in a specific order. Two `staticDataset` entries define the gauge bounds, and one `serviceDataset` supplies the measured value.

```json
"datasets": [
  {
    "type": "staticDataset",
    "name": "min",
    "data": 0
  },
  {
    "type": "staticDataset",
    "name": "max",
    "data": 100
  },
  {
    "type": "serviceDataset",
    "name": "main",
    "dataSource": { ... },
    "statisticDefinitions": [ ... ],
    ...
  }
]
```

### staticDataset

The gauge introduces a dataset type not seen in other widgets. Static datasets supply hardcoded numeric values rather than querying a service.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"staticDataset"`. |
| `name` | string | Yes | `"min"` for the gauge minimum bound, `"max"` for the gauge maximum bound. |
| `data` | number | Yes | The fixed numeric value. For example, `0` for min and `100` for max. |

### serviceDataset

The `"main"` dataset follows the same structure as other widget types (indicator, chart, etc.).

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"serviceDataset"`. |
| `name` | string | Yes | Must be `"main"` for the primary value dataset. |
| `dataSource` | object | Yes | Identifies the data source. See [layerDataSource](#layerdatasource). |
| `groupByFields` | array | No | Fields to group by. Usually empty `[]` for gauges. |
| `orderByFields` | array | No | Fields to order by. Usually empty `[]` for gauges. |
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

When reusing this gauge JSON as a template, replace these values:

| Property Path | What to Change | Notes |
|---------------|----------------|-------|
| `id` | Generate a new UUID v4 | Must be unique across the entire dashboard |
| `name` | Set a descriptive name | Shown in the element list; used by actions/selectors |
| `datasets[0].data` | Gauge minimum value | The `"min"` static dataset. `0` is typical but can be any number |
| `datasets[1].data` | Gauge maximum value | The `"max"` static dataset. Set to expected upper bound |
| `datasets[2].dataSource.itemId` | Target web map item ID | The ArcGIS Online item ID of the web map |
| `datasets[2].dataSource.layerId` | Target layer ID | Must match the layer ID within the web map (see [Gotchas](#gotchas)) |
| `datasets[2].statisticDefinitions[0].onStatisticField` | Target field name | The field to aggregate |
| `datasets[2].statisticDefinitions[0].statisticType` | Desired aggregation | `"count"`, `"sum"`, `"avg"`, `"min"`, `"max"` |
| `datasets[2].statisticDefinitions[0].outStatisticFieldName` | Update alias to match | Convention: `STATTYPE_FIELDNAME` |
| `chartConfig.series[0].x` | Statistic field alias | Must match `outStatisticFieldName` from the dataset |
| `chartConfig.axes[0].guides[1].style.color` | Value fill color | RGBA array, e.g., `[20, 158, 206, 255]` for default blue |
| `chartConfig.innerRadius` | Arc thickness | Higher values (closer to 100) produce thinner arcs |
| `valueFormat.maximumFractionDigits` | Decimal precision | `0` for integers, `1` or `2` for decimals |
| `displayAsPercentage` | Percentage mode | Set to `true` to show value as percentage of max |

---

## Configuration Variations

> Placeholder for future experiments. Planned areas to capture:

### Custom Min/Max Ranges (TODO)

The `staticDataset` entries for `"min"` and `"max"` can use dynamic values from a service instead of hardcoded numbers. Capture the JSON structure when min or max is bound to a `serviceDataset` instead of a `staticDataset`.

### Color Bands / Color Thresholds (TODO)

The `colorThresholds` array at the widget top level can define colored bands that segment the gauge arc (e.g., green/yellow/red zones). Capture the JSON structure when color thresholds are configured. These likely also add additional `chartGuide` entries within the `axes[0].guides` array.

### Reference Lines (TODO)

Guides may support additional entries beyond the background and value guides. Capture the JSON structure when reference lines or target markers are added to the gauge.

### Meter Style with Needle (TODO)

When `style` is `"meter"`, the gauge displays a needle instead of a progress fill. The `needle.visible` property would be `true`, and the visual presentation differs significantly. Capture the JSON differences between `"progress"` and `"meter"` styles.

### Feature Value Mode (TODO)

When `valueType` is `"feature"`, the gauge displays a single feature attribute instead of a statistic. The `statisticDefinitions` array would be absent or empty. Capture this variation.

---

## Gotchas

1. **Three datasets are required, not one.** Unlike indicators, tables, charts, and lists (which use a single `"main"` dataset), the gauge requires exactly three datasets: `"min"` (staticDataset), `"max"` (staticDataset), and `"main"` (serviceDataset). Omitting the `"min"` or `"max"` datasets will break the gauge. The order in the array matters -- `min` first, `max` second, `main` third.

2. **`staticDataset` is a gauge-specific dataset type.** The `"staticDataset"` type with a `"data"` property holding a raw numeric value is unique to the gauge widget. Other widgets do not use this dataset type. Do not confuse it with `"serviceDataset"`.

3. **`chartConfig.series[0].x` must match `outStatisticFieldName`.** The series `x` property binds to the statistic alias. If you change the statistic definition, you must also update the series `x` value. For example, if `outStatisticFieldName` is `"SUM_Score"`, then `series[0].x` must also be `"SUM_Score"`.

4. **The value guide has no `end` property.** In the `guides` array, the background guide has both `start` and `end` (covering the full 0%-100% range), but the value guide only has `start`. Its end position is dynamically computed from the queried data value. Do not add an `end` property to the value guide.

5. **`innerRadius` controls arc thickness, not position.** The `chartConfig.innerRadius` value (default `75`) determines how thick the arc band is. A value of `75` means the inner edge of the arc is at 75% of the outer radius, resulting in a 25%-wide band. Higher values produce thinner arcs; lower values produce thicker arcs.

6. **`startAngle` and `endAngle` define the arc sweep.** The defaults of `-210` and `30` create a 240-degree arc with a 120-degree gap at the bottom. These are measured in degrees where 0 is the 3 o'clock position. Changing these values alters the arc shape (e.g., setting them to `-180` and `0` creates a semicircle).

7. **`layerId` format is non-standard.** Same as other widgets: the `layerId` value (e.g., `"19b8eed9f02-layer-25"`) is not a simple integer. It must be extracted from the web map or copied from an existing working dashboard.

8. **`itemId` is the web map, not the feature service.** The `dataSource.itemId` points to the web map item that contains the layer, not directly to the feature service or feature layer item.

9. **`style` defaults to `"progress"`.** The captured snapshot uses `"progress"` style with `needle.visible: false`. If you want a needle-style gauge, change `style` to `"meter"` and set `needle.visible: true`. The two styles have different visual behaviors.

10. **`displayAsPercentage` changes the inner label only.** Setting this to `true` converts the displayed inner label to show the value as a percentage of the max, but it does not change the underlying data or the arc fill behavior.
