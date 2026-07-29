# Header

The header element defines the top bar of an ArcGIS Dashboard. It is **not** a widget -- it lives at `desktopView.header` in the dashboard JSON, outside the `widgets` array.

## Minimal JSON

Captured from the baseline dashboard snapshot (item `76d584ab867347e7bfb7b74e68936db3`).

```json
{
  "type": "header",
  "title": "{item/title}",
  "logoSize": "small",
  "backgroundImageSizing": "fit-height",
  "normalBackgroundImagePlacement": "left",
  "horizontalBackgroundImagePlacement": "top",
  "showSignOutMenu": true,
  "subtitlePlacement": "sameLine",
  "showMargin": true,
  "menuContents": []
}
```

## Properties Reference

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | string | Yes | Always `"header"`. Identifies this object as the dashboard header. |
| `title` | string | Yes | Display title for the dashboard. Supports data-binding tokens such as `{item/title}`. |
| `logoSize` | string | No | Size of the logo image. Observed value: `"small"`. Likely options: `"small"`, `"medium"`, `"large"`. |
| `backgroundImageSizing` | string | No | How a background image is scaled to fill the header. Observed value: `"fit-height"`. |
| `normalBackgroundImagePlacement` | string | No | Placement of the background image in the default (wide) layout. Observed value: `"left"`. |
| `horizontalBackgroundImagePlacement` | string | No | Placement of the background image in a horizontal/narrow layout. Observed value: `"top"`. |
| `showSignOutMenu` | boolean | No | Whether the user sign-out menu appears in the header. Default appears to be `true`. |
| `subtitlePlacement` | string | No | Where the subtitle renders relative to the title. Observed value: `"sameLine"`. Likely options: `"sameLine"`, `"belowTitle"`. |
| `showMargin` | boolean | No | Whether a visual margin/padding is applied around the header content. |
| `menuContents` | array | No | Array of custom menu items or action buttons in the header. Empty array `[]` means no custom menu items. |

**Properties not present in the baseline but likely supported:**

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `subtitle` | string | No | Subtitle text displayed alongside or below the title. |
| `logoIcon` | string | No | URL or reference to a custom logo image. |
| `backgroundColor` | string/object | No | Background color of the header bar. |
| `backgroundImage` | object | No | Background image configuration object. |
| `selectors` | array | No | Category or number selectors embedded in the header. |

## Data Binding Patterns

The header supports ArcGIS Dashboard expression tokens in the `title` property.

- **`{item/title}`** -- Resolves to the ArcGIS Online/Portal item title of the dashboard itself. This means the header title automatically stays in sync with whatever the item is named in the portal. Changing the item title in ArcGIS Online will change what displays in the header at runtime.

If a `subtitle` property is added, it likely supports the same token syntax.

## Substitution Points

When reusing or templating a dashboard, these are the header properties you will typically customize:

| Property | What to Change | Notes |
|----------|---------------|-------|
| `title` | Set to a literal string or keep `{item/title}` for dynamic binding | Use a literal string if the header title should differ from the portal item title. |
| `subtitle` | Add this property with descriptive text if a subtitle is needed | Not present in the baseline; add it as a new key. |
| `logoIcon` | Add this property with a URL to a custom logo | Not present in the baseline; add it as a new key. |
| `menuContents` | Populate with menu item objects for custom header actions | Currently an empty array. Structure of menu item objects TBD. |
| `showSignOutMenu` | Set to `false` for public-facing dashboards where sign-out is unnecessary | |

## Configuration Variations

> Placeholder for future captures. As new header configurations are tested (custom logos, subtitles, background images, menu items, selectors), add the full JSON and notes here.

## Gotchas

1. **Header is NOT in the widgets array.** The header lives at `desktopView.header` in the top-level dashboard JSON. Do not look for it in `desktopView.widgets` -- it will not be there. This is different from every other dashboard element.

2. **`{item/title}` is a runtime token, not a literal string.** It gets replaced at render time with the dashboard's ArcGIS Online/Portal item title. If you set `title` to a plain string like `"My Dashboard"`, it becomes a static title that no longer tracks the item name.

3. **Background image properties exist even without an image.** The baseline JSON includes `backgroundImageSizing`, `normalBackgroundImagePlacement`, and `horizontalBackgroundImagePlacement` even though no background image is configured. These are default values that only take effect when a `backgroundImage` property is added.

4. **`menuContents` is an empty array, not absent.** When no custom menu items exist, the property is still present as `[]` rather than being omitted. Maintain this pattern when generating dashboard JSON.

5. **`showMargin` affects visual spacing.** Setting this to `false` removes padding around the header content, making it flush against the edges. The default in the baseline is `true`.
