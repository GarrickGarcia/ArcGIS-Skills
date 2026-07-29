# Map

## Minimal JSON

Captured from baseline dashboard snapshot (`Test Auto Create Dash`).

```json
{
  "id": "2f8ba8a9-33d8-4c3e-b129-6eabe10e2ac1",
  "name": "Test Auto Create Dash Map",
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
  "type": "mapWidget",
  "flashRepeats": 3,
  "itemId": "f0e4b479564145d0a68128efbac3051d",
  "mapTools": [],
  "showMeasureTool": false,
  "showNavigation": false,
  "showPanRotate": false,
  "showLocate": false,
  "showCompass": false,
  "showPopup": true,
  "scalebarStyle": "none",
  "editingEnabled": false,
  "trackedFeatureRadius": 60,
  "selectTool": {
    "type": "selectTool",
    "clickToSelect": false,
    "advanceSketchTools": []
  }
}
```

## Properties Reference

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string (UUID) | Yes | Unique identifier for this element. Must match the corresponding layout element's `id`. |
| `name` | string | Yes | Display name shown in the dashboard editor and element list. |
| `type` | string | Yes | Must be `"mapWidget"` for map elements. |
| `itemId` | string | Yes | The ArcGIS Online item ID of a **Web Map**. This is NOT a feature layer ID. |
| `showLastUpdate` | boolean | No | Whether to display a timestamp of the last data refresh. Default `false`. |
| `noDataState` | object | No | Controls appearance when no data is available. Contains `verticalAlignment`, `showTopCaption`, `showBottomCaption`. |
| `noFilterState` | object | No | Controls appearance when no filter is active. Same structure as `noDataState`. |
| `flashRepeats` | number | No | Number of times features flash when highlighted by actions/selections. Default `3`. |
| `mapTools` | array | No | List of enabled map tools (e.g., zoom, bookmarks). Empty array `[]` by default. |
| `showMeasureTool` | boolean | No | Show the measurement tool on the map. Default `false`. |
| `showNavigation` | boolean | No | Show zoom in/out navigation controls. Default `false`. |
| `showPanRotate` | boolean | No | Show the pan/rotate joystick control. Default `false`. |
| `showLocate` | boolean | No | Show the "locate me" geolocation button. Default `false`. |
| `showCompass` | boolean | No | Show the compass/north arrow. Default `false`. |
| `showPopup` | boolean | No | Allow feature popups on click. Default `true`. |
| `scalebarStyle` | string | No | Scalebar display style. Known values: `"none"`, `"line"`, `"ruler"`. Default `"none"`. |
| `editingEnabled` | boolean | No | Whether feature editing is enabled on the map. Default `false`. |
| `trackedFeatureRadius` | number | No | Radius (in pixels) for tracked feature proximity detection. Default `60`. |
| `selectTool` | object | No | Configuration for the feature selection tool. See sub-properties below. |
| `selectTool.type` | string | No | Must be `"selectTool"`. |
| `selectTool.clickToSelect` | boolean | No | Whether clicking a feature selects it (for filtering other elements). Default `false`. |
| `selectTool.advanceSketchTools` | array | No | List of advanced selection sketch tools (lasso, rectangle, etc.). Empty by default. |

## Data Binding Patterns

The map widget is fundamentally different from data-driven elements like indicators, lists, or serial charts:

- **No `datasets` array.** The map widget does NOT contain a `datasets` property. It does not directly reference feature layers or define data sources.
- **Data comes from the Web Map.** The `itemId` property points to a Web Map item in ArcGIS Online. All layers, symbology, popups, and extent are defined within that web map.
- **Layers are inherited.** Whatever layers exist in the referenced web map appear in the dashboard map widget automatically.
- **Other elements reference the map's layers.** Other dashboard elements (indicators, lists, charts) can reference layers from this map via their own `datasets` array, using the map's web map layers as data sources.

Pattern:
```
mapWidget.itemId  -->  Web Map (ArcGIS Online item)  -->  Contains feature layers
                                                           ^
Other dashboard elements reference these layers via their datasets array
```

## Substitution Points

When reusing this element in a new dashboard, update these properties:

| Property | Action | Notes |
|----------|--------|-------|
| `id` | Generate a new UUID v4 | Must be unique within the dashboard. Must match the `id` in the corresponding layout element. |
| `name` | Set to a meaningful display name | Shown in the dashboard editor element list. |
| `itemId` | Replace with target Web Map item ID | Must be a Web Map item ID from ArcGIS Online, NOT a feature layer ID. The web map must be accessible to the dashboard's portal. |

All other properties can typically remain at their defaults for a basic map widget.

## Configuration Variations

> To be populated as additional map configurations are captured from experiments (e.g., maps with tools enabled, editing enabled, different scalebar styles, selection tools configured).

## Gotchas

1. **`itemId` is a Web Map, not a feature layer.** The most critical distinction. If you pass a feature layer item ID, the map will fail to load. The item must be of type "Web Map" in ArcGIS Online.

2. **Map tools are empty by default.** The `mapTools` array is `[]` in the default configuration. Tools like zoom, bookmarks, basemap switcher, and search must be explicitly added.

3. **Layout position is separate.** The map widget JSON only defines the map's configuration. Its position, size, and placement within the dashboard are controlled by a separate layout element that references this widget by its `id`. Moving or resizing the map requires editing the layout structure, not the map widget JSON.

4. **No datasets array.** Unlike indicators, lists, and charts, the map widget has no `datasets` property. Do not try to add one -- data binding is handled entirely through the referenced web map.

5. **All UI controls default to off.** Navigation, compass, locate, pan/rotate, measure tool, and scalebar are all disabled by default. They must be explicitly enabled if desired.

6. **`showPopup` defaults to true.** Unlike the other UI controls, popups are enabled by default. Set to `false` to suppress feature popups.

7. **`selectTool.clickToSelect` defaults to false.** Feature selection for cross-filtering other dashboard elements is not enabled by default. This must be explicitly turned on for the map to act as a selector/filter source.
