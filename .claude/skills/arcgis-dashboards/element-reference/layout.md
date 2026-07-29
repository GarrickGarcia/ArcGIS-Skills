# Layout & Positioning

## Minimal JSON

Captured from baseline dashboard snapshot (two side-by-side map widgets, 50/50 split).

```json
{
  "desktopView": {
    "layout": {
      "type": "dockingLayout",
      "rootElement": {
        "width": 1,
        "height": 1,
        "id": "53893758-a08e-4c59-a590-3e7d8f712946",
        "elements": [
          {
            "width": 0.49925755735614913,
            "height": 1,
            "type": "itemLayoutElement",
            "id": "2f8ba8a9-33d8-4c3e-b129-6eabe10e2ac1"
          },
          {
            "width": 0.500742442643851,
            "height": 1,
            "type": "itemLayoutElement",
            "id": "b01a43d0-5e4a-42a1-a109-1d7d48125ae0"
          }
        ],
        "type": "stackLayoutElement",
        "orientation": "col"
      }
    },
    "type": "desktop",
    "widgets": [],
    "settings": {
      "allowElementResizing": false,
      "allowElementExpansion": false,
      "allowReset": false
    },
    "header": {}
  }
}
```

**Top-level `desktopView` contains:**
- `layout` -- the docking layout tree (documented below)
- `widgets` -- array of widget definitions (see per-element docs)
- `settings` -- end-user interaction toggles
- `header` -- dashboard header/title bar configuration

There is also a top-level `elementMappings` object (outside `desktopView`) which was empty in the baseline snapshot.

## Properties Reference

### Layout Object

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Always `"dockingLayout"` for desktop dashboards |
| `rootElement` | object | Yes | The top-level layout element that fills the entire dashboard area |

### stackLayoutElement (container)

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | `"stackLayoutElement"` -- a container that arranges children |
| `id` | string (UUID) | Yes | Unique identifier for this container |
| `orientation` | string | Yes | `"col"` = children placed side-by-side (columns); `"row"` = children stacked vertically (rows) |
| `width` | number | Yes | Proportional width as fraction of parent (0.0 to 1.0) |
| `height` | number | Yes | Proportional height as fraction of parent (0.0 to 1.0) |
| `elements` | array | Yes | Ordered array of child layout elements (itemLayoutElement or nested stackLayoutElement) |

### itemLayoutElement (leaf / widget slot)

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | `"itemLayoutElement"` -- represents a single widget slot |
| `id` | string (UUID) | Yes | Must match a widget's `id` in the `widgets` array |
| `width` | number | Yes | Proportional width as fraction of parent (0.0 to 1.0) |
| `height` | number | Yes | Proportional height as fraction of parent (0.0 to 1.0) |

### desktopView.settings

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `allowElementResizing` | boolean | No | Whether end users can resize panels at runtime |
| `allowElementExpansion` | boolean | No | Whether end users can expand/maximize panels at runtime |
| `allowReset` | boolean | No | Whether end users can reset the layout at runtime |

## Data Binding Patterns

Layout elements bind to widgets through **matching IDs**:

- Each `itemLayoutElement.id` in the layout tree must correspond to a widget's `id` in the `desktopView.widgets` array.
- The layout tree defines *where* a widget appears and *how much space* it occupies.
- The `widgets` array defines *what* each widget is (map, chart, indicator, etc.) and its configuration.
- A `stackLayoutElement` is purely structural -- it groups child elements but does not itself correspond to a widget.

```
Layout tree                          Widgets array
-----------                          -------------
stackLayoutElement (root)
  +-- itemLayoutElement  --------->  widgets[0] (matched by id)
       id: "2f8ba8a9-..."               id: "2f8ba8a9-..."
  +-- itemLayoutElement  --------->  widgets[1] (matched by id)
       id: "b01a43d0-..."               id: "b01a43d0-..."
```

## Substitution Points

When reusing or programmatically generating a layout:

| What to change | Where | Notes |
|----------------|-------|-------|
| Widget IDs | `itemLayoutElement.id` | Must match the corresponding widget's `id` in the `widgets` array. Generate new UUIDs for new dashboards. |
| Container IDs | `stackLayoutElement.id` | Must be unique UUIDs. Do not need to match anything in `widgets`. |
| Width/Height | `width` and `height` on all elements | Fractions of 1.0 relative to parent. Children's widths (in `"col"` orientation) or heights (in `"row"` orientation) should sum to ~1.0. |
| Orientation | `stackLayoutElement.orientation` | `"col"` for side-by-side, `"row"` for top-to-bottom |
| Number of children | `elements` array | Add or remove `itemLayoutElement` entries (and matching widgets) as needed |

## Configuration Variations

> Placeholder -- will be updated as experiments capture additional patterns.

**Planned experiments:**
- Row orientation (vertical stacking)
- Nested stacks (grid layouts via stack-within-stack)
- Grouping / tabbed elements
- Unequal splits (e.g., 70/30, 1/3 + 1/3 + 1/3)
- Three or more elements in a single stack
- Docked side panels

## Gotchas

1. **Width and height are fractions of 1.0, not pixels.** The rootElement uses `width: 1, height: 1` to fill the entire dashboard area. All children use fractional values relative to their parent container.

2. **IDs must match between layout and widgets.** Every `itemLayoutElement.id` must have a corresponding entry in `desktopView.widgets` with the same `id`. Mismatched or missing IDs will cause the widget to not render.

3. **Orientation naming is counterintuitive.** `"col"` means children are arranged as columns (side-by-side horizontally). `"row"` means children are arranged as rows (stacked vertically). Think of it as "the children ARE columns" or "the children ARE rows."

4. **Child widths/heights should sum to ~1.0.** In the baseline, the two children have widths `0.4993 + 0.5007 = 1.0`. The dashboard appears to tolerate minor floating-point drift but the sum should be close to 1.0 along the split axis.

5. **The non-split axis is always 1.0.** In a `"col"` orientation, each child has `height: 1` (full height of parent). In a `"row"` orientation, each child would have `width: 1` (full width of parent).

6. **Container IDs do not bind to widgets.** Only `itemLayoutElement` IDs need to match widgets. The `stackLayoutElement` IDs are structural-only and just need to be unique UUIDs.

7. **`elementMappings` exists at the top level** (outside `desktopView`) and was empty in the baseline. Its role is not yet documented -- may relate to actions, filters, or cross-widget communication.
