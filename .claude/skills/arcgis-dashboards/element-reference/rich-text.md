# Rich Text

**Widget type:** `richTextWidget`

A static content element for displaying labels, descriptions, titles, or instructional text on a dashboard. This is the simplest widget type -- it contains no datasets and no data binding. The content is raw HTML rendered directly in the dashboard panel.

---

## Minimal JSON

Captured from snapshot `2026-02-05_173739_rich-text-skeleton.json` (item `76d584ab867347e7bfb7b74e68936db3`).

```json
{
  "id": "6b85a947-8d36-40cf-b46d-d26ffcdb1ea8",
  "name": "Rich text (1)",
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
  "type": "richTextWidget",
  "text": "<p>Dashboard Summary - Manhole Inspection Overview</p>"
}
```

---

## Properties Reference

### Top-Level Properties

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string (UUID) | Yes | Unique identifier for the widget. Must be unique across the entire dashboard. |
| `name` | string | Yes | Display name shown in the element list. |
| `type` | string | Yes | Must be `"richTextWidget"`. |
| `text` | string | Yes | Raw HTML content to render. Wrapped in HTML tags (e.g., `<p>...</p>`). |
| `showLastUpdate` | boolean | No | Whether to show the timestamp of the last data refresh. Default `false`. Generally irrelevant for static content. |
| `noDataState` | object | No | Display settings when no data is available. See [State Objects](#state-objects). |
| `noFilterState` | object | No | Display settings when no filter is applied. See [State Objects](#state-objects). |

### State Objects

`noDataState` and `noFilterState` share this structure:

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `verticalAlignment` | string | No | Vertical alignment of content. Known values: `"middle"`, `"top"`, `"bottom"`. |
| `showTopCaption` | boolean | No | Whether to show the top caption in this state. |
| `showBottomCaption` | boolean | No | Whether to show the bottom caption in this state. |

---

## Data Binding

**This widget has no data binding.** There is no `datasets` array. The rich text widget is purely static content. It does not connect to any feature layer, web map, or data source.

---

## Substitution Points

When reusing this JSON as a template, replace these values:

| Property Path | What to Change | Notes |
|---------------|----------------|-------|
| `id` | Generate a new UUID v4 | Must be unique across the entire dashboard |
| `name` | Set a descriptive name | Shown in the element list |
| `text` | Set the HTML content | Must be valid HTML; typically wrapped in `<p>` tags |

---

## Configuration Variations

### HTML Formatting (TODO)

The `text` property accepts raw HTML. Capture examples with:
- Bold, italic, underline (`<strong>`, `<em>`, `<u>`)
- Multiple paragraphs
- Lists (`<ul>`, `<ol>`)
- Links (`<a href="...">`)
- Inline styles (font size, color, alignment)

### Dynamic Text with Field Tokens (TODO)

Investigate whether rich text supports dashboard tokens such as `{item/title}` or field references from other elements. If supported, this would elevate the widget beyond purely static content.

---

## Gotchas

1. **No datasets at all.** Unlike every other widget type, the rich text widget has no `datasets` array. Do not add one -- the widget is purely static.

2. **`text` is raw HTML.** The content is rendered as HTML, not plain text. Always wrap content in appropriate HTML tags (at minimum `<p>...</p>`). Untagged plain text may render but could behave unpredictably.

3. **Simplest widget type.** With only 7 top-level properties (compared to 15+ for data-bound widgets), this is the easiest widget to create programmatically. It is a good starting point for template assembly.

4. **State objects are present but largely irrelevant.** The `noDataState` and `noFilterState` objects exist on the widget (like all widgets) but have no practical effect since there is no data to be absent. Include them for consistency with the dashboard schema.
