---
name: arcgis-dashboards
description: Build ArcGIS Dashboard JSON definitions from natural language requests. Use when creating, modifying, or templating ArcGIS dashboards.
---

# ArcGIS Dashboard Builder Skill

Build ArcGIS Dashboard JSON definitions from natural language requests.

## Decision Tree

```
User Request
    |
    v
Is this a standard dashboard type?
    |-- Yes --> Load template from templates/, apply substitutions (see substitution-guide.md)
    |-- No  --> What modifications needed?
                    |-- Add element --> Consult element-reference/
                    |-- Change layout --> Consult element-reference/layout.md
                    |-- Custom logic --> Consult element-reference/data-expressions.md
                    |-- Wire interactions --> Consult element-reference/actions-wiring.md
```

## Quick Start

1. Start from a template in `templates/` if one matches the use case
2. Swap IDs, field names, titles using `substitution-guide.md`
3. Add/modify elements using JSON patterns from `element-reference/`
4. Push to ArcGIS Online via `scripts/push_dashboard.py`

## Element Reference

See `element-reference/_index.md` for a quick lookup of all documented elements.

## Key Files

| File | Purpose |
|------|---------|
| `substitution-guide.md` | How to swap IDs, fields, titles for reuse |
| `element-reference/_index.md` | Quick element lookup table |
| `element-reference/layout.md` | Positioning and layout patterns |
| `templates/` | Complete dashboard JSON templates |
| `examples/` | Standalone JSON snippets |
