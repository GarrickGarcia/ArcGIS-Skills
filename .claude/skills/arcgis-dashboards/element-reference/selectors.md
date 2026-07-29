# Selectors

Selectors are interactive filter controls that appear in the dashboard **header**, not in the main widget panel. They allow users to filter data across the dashboard by selecting categories, numeric ranges, or date ranges.

**Critical:** Selectors live at `desktopView.header.selectors[]`, NOT in `desktopView.widgets[]`. They are structurally part of the header object and have no corresponding entry in the layout's `dockingLayout` element tree.

---

## Category Selector

**Widget type:** `categorySelectorWidget`

Displays a dropdown (or list) of category values drawn from a feature layer field. When the user selects a value, other dashboard elements wired to this selector filter their data accordingly. Categories are derived from feature attribute values via the `category.type: "features"` pattern.

---

### Minimal JSON

Captured from snapshot `2026-02-05_171924_category-selector-skeleton.json` (item `76d584ab867347e7bfb7b74e68936db3`). This object is an entry in the `desktopView.header.selectors[]` array.

```json
{
  "id": "a1479048-8794-4635-9451-8362e86d9b15",
  "name": "Category selector (1)",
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
  "type": "categorySelectorWidget",
  "category": {
    "type": "features",
    "itemText": "{field/CoverCond}"
  },
  "selection": {
    "allowNone": false,
    "noneLabelPlacement": "first",
    "type": "single",
    "defaultSelection": "first"
  },
  "showFilter": false,
  "displayType": "list",
  "maxSize": "compact",
  "presentationMode": "dropdown"
}
```

---

### Properties Reference

#### Top-Level Properties

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string (UUID) | Yes | Unique identifier. Must be unique across the entire dashboard (widgets and selectors alike). |
| `name` | string | Yes | Display name shown in the header and used for action wiring. |
| `type` | string | Yes | Must be `"categorySelectorWidget"`. |
| `showLastUpdate` | boolean | No | Whether to show the timestamp of the last data refresh. Default `false`. |
| `datasets` | array | Yes | Array of dataset objects supplying category values. See [Data Binding Patterns](#data-binding-patterns). |
| `category` | object | Yes | Defines how categories are generated. See [category](#category). |
| `selection` | object | Yes | Controls selection behavior (single/multi, default, allow-none). See [selection](#selection). |
| `showFilter` | boolean | No | Whether to show a search/filter box within the selector. Default `false`. |
| `displayType` | string | Yes | How category items are rendered. Known values: `"list"`. |
| `maxSize` | string | No | Controls the maximum size of the selector in the header. Known values: `"compact"`. |
| `presentationMode` | string | Yes | How the selector is presented to the user. Known values: `"dropdown"`. |
| `noDataState` | object | No | Display settings when the dataset returns no data. See [State Objects](#state-objects). |
| `noFilterState` | object | No | Display settings when no filter is applied. |

#### category

Defines the source of the category values displayed in the selector.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | How categories are derived. `"features"` means each feature's field value becomes a category item. |
| `itemText` | string | Yes | Template for the display text of each category item. Uses `{field/FIELDNAME}` token syntax to reference a feature attribute. |

The `type` value `"features"` indicates categories come directly from feature attribute values in the dataset. The field referenced in `itemText` serves as both the display field and the operator field -- the selector filters by matching the value shown.

#### selection

Controls how users interact with the selector choices.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Selection mode. Known values: `"single"`, `"multi"`. |
| `allowNone` | boolean | No | Whether the user can deselect all categories (no filter applied). Default `false`. |
| `noneLabelPlacement` | string | No | Where the "None" option appears in the list. Known values: `"first"`. |
| `defaultSelection` | string | No | Which item is selected on load. Known values: `"first"` (selects the first category item). |

#### State Objects

`noDataState` and `noFilterState` share this structure:

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `verticalAlignment` | string | No | Vertical alignment of content. Known values: `"middle"`, `"top"`, `"bottom"`. |
| `showTopCaption` | boolean | No | Whether to show the top section text in this state. |
| `showBottomCaption` | boolean | No | Whether to show the bottom section text in this state. |

---

### Data Binding Patterns

#### datasets Array

The category selector expects exactly one dataset in the `datasets` array. Unlike indicators and charts, the category selector uses **no** `statisticDefinitions` -- it queries raw features to build the category list.

```json
"datasets": [
  {
    "type": "serviceDataset",
    "name": "main",
    "dataSource": {
      "type": "layerDataSource",
      "itemId": "<WEB_MAP_ITEM_ID>",
      "layerId": "<LAYER_ID>"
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
]
```

#### serviceDataset

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"serviceDataset"`. |
| `name` | string | Yes | Must be `"main"` for the primary dataset. |
| `dataSource` | object | Yes | Identifies the data source. See [layerDataSource](#layerdatasource). |
| `groupByFields` | array | No | Fields to group by. Empty `[]` for category selectors (grouping happens via the `category` object). |
| `orderByFields` | array | No | Fields to order by. Empty `[]` uses default order. |
| `statisticDefinitions` | array | No | Must be empty `[]` for category selectors. Categories use raw features, not aggregations. |
| `maxFeatures` | number | No | Maximum number of features to query. Default `50`. Increase if the category list may exceed 50 unique values. |
| `outFields` | array | No | Fields to return. `["*"]` returns all fields. |
| `returnDistinctValues` | boolean | No | Whether to return only distinct values. Default `false`. |
| `allowSourceDownload` | boolean | No | Whether source data download is allowed. Default `false`. |
| `allowSummaryDownload` | boolean | No | Whether summary data download is allowed. Default `false`. |

#### layerDataSource

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"layerDataSource"`. |
| `itemId` | string | Yes | The ArcGIS Online item ID of the **web map** containing the layer. |
| `layerId` | string | Yes | The layer identifier within the web map. Format is non-obvious -- see [Gotchas](#gotchas). |

---

### Substitution Points

When reusing this category selector JSON as a template, replace these values:

| Property Path | What to Change | Notes |
|---------------|----------------|-------|
| `id` | Generate a new UUID v4 | Must be unique across the entire dashboard (both widgets and selectors) |
| `name` | Set a descriptive name | Shown in the header; used for action wiring |
| `datasets[0].dataSource.itemId` | Target web map item ID | The ArcGIS Online item ID of the web map |
| `datasets[0].dataSource.layerId` | Target layer ID | Must match the layer ID within the web map (see [Gotchas](#gotchas)) |
| `category.itemText` | Target field token | Use `{field/FIELDNAME}` syntax with the field whose values become categories |
| `selection.type` | `"single"` or `"multi"` | Whether the user can select one or multiple categories |
| `selection.allowNone` | `true` or `false` | Whether "no selection" (show all) is allowed |
| `selection.defaultSelection` | `"first"` or other | Which item is selected on initial load |
| `datasets[0].maxFeatures` | Increase if needed | Must be large enough to cover all unique category values |
| `presentationMode` | `"dropdown"` or other | How the selector is displayed (dropdown is the default) |

---

### Configuration Variations

> Placeholder for future experiments. Planned areas to capture:

#### Multi-Select Mode (TODO)

When `selection.type` is `"multi"`, the selector allows choosing multiple category values simultaneously. Capture how the JSON differs and how `allowNone` interacts with multi-select.

#### Grouped Categories (TODO)

When `category.type` uses a mode other than `"features"` (e.g., grouped values or predefined lists). Capture the alternate `category` object structure.

#### Wired to Filter Other Elements (TODO)

Capture the `elementMappings` or action wiring JSON that connects a category selector to other dashboard elements (map, chart, table, etc.) so that selecting a category filters downstream data.

---

## Number Selector (TODO)

> Not yet captured. Placeholder for the `numberSelectorWidget` type. Number selectors allow users to filter by numeric range (slider or input). They also live in `desktopView.header.selectors[]`.

---

## Date Selector

**Widget type:** `dateSelectorWidget`

A standalone date picker control that lets users filter dashboard data by date or date range. Unlike the Category Selector, the Date Selector is **not bound to any data source at creation time**. Its `datasets` array is intentionally empty. Instead, it is wired to target layers and date fields through the **Actions** system after creation. This makes it a purely standalone filter control -- it does not query a feature layer to populate its choices.

---

### Minimal JSON

Captured from snapshot `2026-02-05_173257_date-selector-skeleton.json` (item `76d584ab867347e7bfb7b74e68936db3`). This object is at `desktopView.header.selectors[1]`.

```json
{
  "id": "f81e6d29-2f80-4ab3-bd82-676866457865",
  "name": "Date selector (1)",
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
  "datasets": [],
  "type": "dateSelectorWidget",
  "optionType": "datePicker",
  "datePickerOption": {
    "type": "datePicker",
    "displayType": "calendar",
    "selectionType": "single",
    "unit": "minute",
    "operator": "is_on",
    "minDefaultType": "none",
    "maxDefaultType": "none",
    "monthFormat": "numeric"
  },
  "presentationMode": "dropdown"
}
```

---

### Properties Reference

#### Top-Level Properties

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string (UUID) | Yes | Unique identifier. Must be unique across the entire dashboard (widgets and selectors alike). |
| `name` | string | Yes | Display name shown in the header and used for action wiring. |
| `type` | string | Yes | Must be `"dateSelectorWidget"`. |
| `showLastUpdate` | boolean | No | Whether to show the timestamp of the last data refresh. Default `false`. |
| `datasets` | array | Yes | **Must be an empty array `[]`.** Date selectors do not bind to a data source. See [Data Binding](#data-binding). |
| `optionType` | string | Yes | The type of date selection interface. Known values: `"datePicker"`. |
| `datePickerOption` | object | Yes | Configuration for the date picker. See [datePickerOption](#datepickeroption). |
| `presentationMode` | string | Yes | How the selector is presented to the user. Known values: `"dropdown"`. |
| `noDataState` | object | No | Display settings when the dataset returns no data. Same structure as Category Selector [State Objects](#state-objects). |
| `noFilterState` | object | No | Display settings when no filter is applied. |

#### datePickerOption

Defines the behavior and appearance of the date picker.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Must be `"datePicker"`. |
| `displayType` | string | Yes | How the date picker is displayed. Known values: `"calendar"`. |
| `selectionType` | string | Yes | Whether the user picks a single date or a range. Known values: `"single"`, `"range"`. |
| `unit` | string | Yes | The time precision of the picker. Known values: `"minute"`, `"hour"`, `"day"`, `"month"`, `"year"`. |
| `operator` | string | Yes | The comparison operator used when filtering. Known values: `"is_on"`, `"is_before"`, `"is_after"`, `"is_between"`, `"is_not_between"`, `"is_not_on"`. For `selectionType: "range"`, `"is_between"` is typical. |
| `minDefaultType` | string | No | Default minimum date behavior on load. `"none"` means no default. |
| `maxDefaultType` | string | No | Default maximum date behavior on load. `"none"` means no default. |
| `monthFormat` | string | No | How months are displayed. Known values: `"numeric"`, `"short"`, `"long"`. |

---

### Data Binding

**The `datasets` array is EMPTY.** This is by design and is the single most important structural difference between the Date Selector and every other dashboard element.

```json
"datasets": []
```

All other elements (maps, indicators, charts, tables, category selectors) bind to a data source at creation time via a `serviceDataset` entry in `datasets[]`. The Date Selector does not. It is a standalone control that provides a user-selected date value. That value is then routed to target layers and their date fields through the **Actions** system (configured via `elementMappings` or the dashboard UI's action wiring panel).

This means:
- You cannot determine which layer or field a Date Selector filters by examining the selector's own JSON.
- The wiring information lives in the Actions configuration, not in the selector definition.
- A single Date Selector can be wired to filter multiple layers on different date fields simultaneously.

---

### Substitution Points

When reusing this Date Selector JSON as a template, replace these values:

| Property Path | What to Change | Notes |
|---------------|----------------|-------|
| `id` | Generate a new UUID v4 | Must be unique across the entire dashboard (both widgets and selectors) |
| `name` | Set a descriptive name | Shown in the header; used for action wiring |
| `datePickerOption.selectionType` | `"single"` or `"range"` | Single date vs. date range selection |
| `datePickerOption.unit` | `"minute"`, `"hour"`, `"day"`, etc. | Time precision of the picker |
| `datePickerOption.operator` | `"is_on"`, `"is_between"`, etc. | Comparison operator used for filtering |
| `datePickerOption.displayType` | `"calendar"` or other | How the picker is rendered |
| `datePickerOption.minDefaultType` | `"none"` or a default type | Whether to pre-populate a minimum date |
| `datePickerOption.maxDefaultType` | `"none"` or a default type | Whether to pre-populate a maximum date |
| `presentationMode` | `"dropdown"` or other | How the selector is displayed in the header |

**After substitution, you must also configure Actions** to wire this selector to one or more target layers and their date fields. The selector alone does nothing without action wiring.

---

### Key Difference from Category Selector

| Aspect | Category Selector | Date Selector |
|--------|-------------------|---------------|
| `type` | `categorySelectorWidget` | `dateSelectorWidget` |
| `datasets` | Populated with a `serviceDataset` pointing to a layer | **Empty array `[]`** |
| Data binding | Bound to a specific layer and field at creation | Not bound to any data source |
| How it filters | Uses its own dataset to query feature values | Provides a date value that is routed via Actions |
| Wiring to targets | Also uses Actions, but has an intrinsic data source | **Entirely dependent on Actions** for any effect |
| Configuration object | `category` + `selection` | `datePickerOption` + `optionType` |

---

## Gotchas

1. **Selectors live in `header.selectors[]`, NOT in `widgets[]`.** This is the single most critical structural difference from all other dashboard elements. Selectors are nested inside the `desktopView.header` object. They do not appear in `desktopView.widgets[]` and do not have a corresponding entry in the `desktopView.layout.rootElement.elements[]` docking layout tree. If you add a selector to `widgets[]` it will not render. If you look for a selector in `widgets[]` you will not find it.

2. **`category.type` is `"features"`, not a field name.** The `category.type` value `"features"` means categories are derived from individual feature attribute values. The actual field is specified in `category.itemText` using the `{field/FIELDNAME}` token. Do not put a field name in `category.type`.

3. **`{field/FIELDNAME}` token syntax differs from indicator tokens.** Indicators use `{calculated/value}` for their computed statistic. Category selectors use `{field/FIELDNAME}` (e.g., `{field/CoverCond}`) to reference a raw feature attribute. These are different token namespaces.

4. **`statisticDefinitions` must be empty.** Category selectors query raw features to populate the dropdown. Unlike indicators, charts, and gauges, there is no aggregation -- `statisticDefinitions` must be an empty array `[]`.

5. **`maxFeatures` limits the category list.** The default is `50`. If the target field has more than 50 unique values, categories will be silently truncated. Increase `maxFeatures` to cover the expected number of unique values.

6. **`datasets[0].name` must be `"main"`.** Same requirement as other widget types -- the primary dataset must be named `"main"`.

7. **Selector IDs must be globally unique.** Even though selectors are not in the `widgets[]` array, their `id` values share the same namespace as widget IDs. Duplicate IDs between a widget and a selector will cause undefined behavior.

8. **`itemId` is the web map, not the feature service.** Same as other elements: `dataSource.itemId` points to the web map item that contains the layer, not directly to the feature service. The `layerId` then identifies the specific layer within that web map.

9. **`layerId` format is non-standard.** The `layerId` value (e.g., `"19b8eed9f02-layer-25"`) is an internal identifier that cannot be guessed. It must be extracted from the web map or copied from a working dashboard.
