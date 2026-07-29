# ArcGIS Dashboard Skill Development Project

## Project Summary
Building a Claude skill for programmatically constructing ArcGIS Dashboard JSON definitions. The Python API is deprecated - JSON manipulation is the only viable path.

## Current Phase
**Element capture complete (14/16). Next: Substitution Guide, Templates, SKILL.md decision tree.**

## Workflow Approach
- **Sub-agent architecture** (validated and efficient):
  - **Browser Agent** (Playwright MCP): adds/configures elements, saves dashboard
  - **Capture Agent** (Bash): runs save_snapshot.py + diff_snapshots.py
  - **Writer Agent** (general-purpose): reads snapshots, writes element-reference docs
  - Orchestrator dispatches agents, never reads large JSON directly
  - Parallelize writer + browser agents for throughput

## Key Resources
- **PROGRESS.md** - Detailed progress tracker with next steps and snapshot inventory
- **WORKFLOW-GUIDE.md** - Full architectural blueprint and iterative development process
- **DraftProjectPlan.md** - Original research findings and rationale

## Test Dashboard
- **Item ID:** `76d584ab867347e7bfb7b74e68936db3`
- **Edit URL:** `https://abonmarche.maps.arcgis.com/apps/dashboards/76d584ab867347e7bfb7b74e68936db3#mode=edit`
- **Current state:** 11 body widgets + 2 header selectors (all element types except Number Selector and Sidebar)

## Skill Structure
```
.claude/skills/arcgis-dashboards/
├── SKILL.md                  # Entry point (with YAML frontmatter)
├── substitution-guide.md     # How to swap IDs/fields (needs population)
├── templates/                # Complete dashboard JSONs (not yet created)
└── element-reference/        # Per-element documentation
    ├── _index.md             # Quick lookup table
    ├── layout.md             # Positioning patterns
    ├── header.md             # Header config
    ├── map.md                # Map widget
    ├── indicator.md          # Indicator widget
    ├── table.md              # Table widget
    ├── serial-chart.md       # Serial chart widget
    ├── pie-chart.md          # Pie chart widget
    ├── list.md               # List widget
    ├── gauge.md              # Gauge widget (unique 3-dataset pattern)
    ├── selectors.md          # Category + Date selectors (header elements)
    ├── rich-text.md          # Rich text (static HTML)
    ├── embedded-content.md   # Embedded content (iframe)
    ├── map-legend.md         # Map legend (cross-widget reference)
    └── details.md            # Details (single feature display)
```

## Browser Automation Notes
- Adding/configuring elements: Works (via Playwright MCP)
- Saving dashboard: Works (Save icon -> "Save" in popover)
- ArcGIS editor uses Calcite Web Components with shadow DOM - JS evaluation needed as fallback
- Chrome MCP may not always be connected - fall back to Playwright MCP
- Resizing panels: Works
- Moving/repositioning elements: Does NOT work reliably (use JSON instead)

## When Resuming Work
1. Read PROGRESS.md for current state and next steps
2. Check latest snapshot in `snapshots/` (should be `details-skeleton.json`)
3. Next priorities: Substitution Guide -> Template Creation -> SKILL.md Decision Tree -> Validation
