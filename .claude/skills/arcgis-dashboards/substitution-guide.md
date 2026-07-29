# Substitution Guide

How to reuse dashboard JSON templates by swapping IDs, fields, and titles.

## Substitution Points

> This file will be populated as element patterns are documented.

### Common Substitutions

| Property | Where Found | What to Change |
|----------|------------|----------------|
| `itemId` | Data source references | ArcGIS Online item ID of the feature layer |
| `layerId` | Data source references | Layer index within the feature service |
| `name` | Widget definitions | Display name of the element |
| `fieldName` | Field references | Attribute field name from the layer |
| `title` | Header, chart axes | User-visible labels |
| `where` | Filter expressions | SQL where clause for data filtering |

### ID Fields (Auto-Generated)

These are auto-generated and must be unique within a dashboard. Generate new UUIDs when cloning:

| Field | Format | Notes |
|-------|--------|-------|
| `id` | UUID string | Unique widget identifier |

## Process

1. Copy template JSON
2. Find-and-replace all substitution points listed above
3. Generate new UUIDs for `id` fields
4. Update data source references to target layers
5. Push via `scripts/push_dashboard.py`
6. Verify in ArcGIS Dashboard viewer
