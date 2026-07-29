# Embedded Content

**Widget type:** `embeddedContentWidget`

Renders external content inside an iframe. Supports three content types: web pages (documents), images, and video. Useful for embedding external reports, live camera feeds, instructional videos, or company logos within a dashboard.

---

## Minimal JSON

Captured from dashboard snapshot (item `76d584ab867347e7bfb7b74e68936db3`).

```json
{
  "id": "16873a9c-46b3-4a09-9681-4a71e5c44b7a",
  "name": "Embedded content (1)",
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
  "type": "embeddedContentWidget",
  "url": "https://www.esri.com",
  "contentType": "document",
  "imageRefreshInterval": 0,
  "videoSettings": {
    "controls": true,
    "autoplay": false,
    "loop": false,
    "muted": false,
    "controlsList": "nodownload"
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
| `type` | string | Yes | Must be `"embeddedContentWidget"`. |
| `showLastUpdate` | boolean | No | Whether to show the timestamp of the last data refresh. Default `false`. |
| `url` | string | Yes | The URL of the content to embed. Can be a web page, image URL, or video URL depending on `contentType`. |
| `contentType` | string | Yes | The type of content being embedded. Known values: `"document"`, `"image"`, `"video"`. |
| `imageRefreshInterval` | number | No | Auto-refresh interval in minutes for image content. `0` means no auto-refresh. Only meaningful when `contentType` is `"image"`. |
| `videoSettings` | object | No | Playback settings for video content. Present in JSON even when `contentType` is not `"video"`. See [videoSettings](#videosettings). |
| `datasets` | array | Yes | Always an empty array `[]` for this widget type. The widget has no data source. |
| `noDataState` | object | No | Display settings when dataset returns no data. See [State Objects](#state-objects). |
| `noFilterState` | object | No | Display settings when no filter is applied. |

### videoSettings

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `controls` | boolean | No | Whether to show video player controls (play, pause, seek, volume). Default `true`. |
| `autoplay` | boolean | No | Whether the video starts playing automatically on load. Default `false`. |
| `loop` | boolean | No | Whether the video loops back to the beginning after finishing. Default `false`. |
| `muted` | boolean | No | Whether the video is muted by default. Default `false`. |
| `controlsList` | string | No | HTML5 `controlsList` attribute value. `"nodownload"` hides the download button in the video player. |

### State Objects

`noDataState` and `noFilterState` share this structure:

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `verticalAlignment` | string | No | Vertical alignment of content. Known values: `"middle"`, `"top"`, `"bottom"`. |
| `showTopCaption` | boolean | No | Whether to show the top section text in this state. |
| `showBottomCaption` | boolean | No | Whether to show the bottom section text in this state. |

---

## Data Binding

The embedded content widget does **not** bind to any data source. The `datasets` array is always empty:

```json
"datasets": []
```

There is no `serviceDataset`, no `dataSource`, and no `statisticDefinitions`. The widget is purely a static content embed driven by the `url` property.

---

## Substitution Points

When reusing this widget JSON as a template, replace these values:

| Property Path | What to Change | Notes |
|---------------|----------------|-------|
| `id` | Generate a new UUID v4 | Must be unique across the entire dashboard |
| `name` | Set a descriptive name | Shown in the element list; used by actions/selectors |
| `url` | Target URL to embed | Must be a full URL including protocol (e.g., `https://`) |
| `contentType` | Set to match the URL content | `"document"` for web pages, `"image"` for images, `"video"` for video files |
| `imageRefreshInterval` | Set refresh interval for images | Only relevant when `contentType` is `"image"`; value in minutes, `0` = no refresh |
| `videoSettings.*` | Adjust video playback behavior | Only relevant when `contentType` is `"video"` |

---

## Configuration Variations

### Image Mode (TODO)

When `contentType` is `"image"`, the URL should point directly to an image file (PNG, JPG, GIF, etc.). The `imageRefreshInterval` property becomes meaningful -- setting it to a nonzero value (in minutes) causes the dashboard to periodically re-fetch the image. This is useful for live camera feeds or auto-updating chart images.

### Video Mode (TODO)

When `contentType` is `"video"`, the URL should point to a video file (MP4, etc.) or a streaming URL. The `videoSettings` object controls playback behavior. Capture a snapshot with a video URL to confirm whether additional properties appear.

### Dynamic URL with Field Tokens (TODO)

Embedded content may support dynamic URLs that incorporate field tokens from another widget's selection (e.g., `https://example.com/report?id={field/ProjectID}`). This would allow the embedded content to change based on user interaction with other dashboard elements. Capture the JSON structure when a dynamic URL is configured via actions/wiring.

---

## Gotchas

1. **X-Frame-Options and Content-Security-Policy headers block many sites.** Many websites (including Google, social media platforms, and banking sites) send HTTP headers (`X-Frame-Options: DENY` or `Content-Security-Policy: frame-ancestors 'none'`) that prevent them from being loaded inside an iframe. If the embedded content shows a blank panel or a browser error, the target site is likely blocking iframe embedding. There is no workaround within the dashboard -- the target site must explicitly allow framing.

2. **`datasets` is always an empty array.** Unlike most other widget types, the embedded content widget has no data binding. The `datasets` array must be present but must be empty `[]`. Do not add a `serviceDataset` entry -- the widget will not use it.

3. **`contentType` determines rendering behavior.** Setting `contentType` to `"document"` renders the URL in a standard iframe. Setting it to `"image"` renders it as an `<img>` element with optional auto-refresh. Setting it to `"video"` renders it with an HTML5 `<video>` player. Using the wrong `contentType` for the URL may result in broken rendering or no content displayed.

4. **`videoSettings` is always present in JSON.** Even when `contentType` is `"document"` or `"image"`, the `videoSettings` object appears in the JSON with default values. It is simply ignored by the rendering engine for non-video content types.

5. **`imageRefreshInterval` is in minutes, not seconds.** The refresh interval for image content is specified in minutes. A value of `0` disables auto-refresh entirely. This property is present regardless of `contentType` but only takes effect for images.

6. **HTTPS is recommended.** Dashboard pages served over HTTPS may block mixed content (HTTP URLs embedded in an HTTPS page). Always use HTTPS URLs for embedded content to avoid browser security warnings or silent blocking.

7. **No `noValueState`.** Unlike the indicator and gauge widgets, the embedded content widget does not have a `noValueState` property. It only has `noDataState` and `noFilterState`, which are largely vestigial since the widget has no data source.
