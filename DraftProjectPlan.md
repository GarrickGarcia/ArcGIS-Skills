# ArcGIS Dashboard Skill Project - Checkpoint Brief
**Date:** January 3, 2026  
**Status:** Architecture defined, ready for capture phase
-----
## Project Goal
Build a Claude skill for programmatically constructing ArcGIS Dashboard JSON definitions, enabling rapid deployment of templated dashboards across municipal clients (water, sewer, stormwater infrastructure).
-----
## Key Research Findings
### Python API Status
- `arcgis.apps.dashboard` module is **DEPRECATED** (v2.0.1) and being **REMOVED** (v2.4.3)
- It targets **Dashboards Classic** (retired September 2022)
- New ArcGIS Dashboards (JS API 4.x) has **no official programmatic API**
- Community consensus: JSON manipulation is the only viable path
### What This Means
- ❌ Scrapped: Any automation via Python API for building dashboards
- ✅ Confirmed: JSON skill approach is correct
- ✅ Confirmed: Template-first workflow is optimal
### Python’s Role (Limited to Item Management)
```python
# Read dashboard JSON
item = gis.content.get("item_id")
dashboard_json = item.get_data()
# Create new dashboard from JSON
new_item = gis.content.add({"type": "Dashboard", "title": "..."}, data=dashboard_json)
# Update (use cautiously - can break dashboards)
item.update(data=modified_json)
```
-----
## Decided Architecture: Template-First Skill
### Rationale
|Workflow                            |Frequency|What’s Needed             |
|------------------------------------|---------|--------------------------|
|Clone template → swap IDs/titles    |~80%     |Substitution patterns only|
|Modify template (add/remove element)|~15%     |Element reference docs    |
|Build from scratch                  |~5%      |Full element documentation|
**Element-by-element docs are reference material, not the main workflow.**
### Skill File Structure
```
/mnt/skills/user/arcgis-dashboards/
├── SKILL.md                      # Entry point: decision tree + workflow
├── templates/
│   ├── water-system-status.json  # Complete working dashboards
│   ├── sewer-system-status.json
│   ├── infrastructure-overview.json
│   └── work-order-tracker.json
├── substitution-guide.md         # PRIMARY DOCUMENT
│   # - Layer ID swapping patterns
│   # - Field name mapping
│   # - Title/branding changes  
│   # - Selector defaults
│   # - Theme colors
└── element-reference/            # APPENDIX - consulted for modifications
   ├── _index.md                 # Quick lookup table
   ├── indicator.md
   ├── serial-chart.md
   ├── table.md
   ├── map.md
   ├── list.md
   ├── selectors.md
   ├── data-expressions.md
   └── actions-wiring.md
```
### How Claude Uses the Skill
**Standard Deployment (80%):**
1. Read SKILL.md → identifies template deployment workflow
1. Load appropriate template JSON
1. Read substitution-guide.md
1. Perform targeted replacements (layer IDs, titles, fields)
1. Output ready-to-publish JSON
1. Never touches element-reference/
**Template Modification (15%):**
1. Read SKILL.md → identifies modification needed
1. Load template + substitution-guide.md
1. Read specific element-reference/ file for the element being added/changed
1. Modify JSON structure
1. Output modified JSON
-----
## Capture Methodology
### Workflow: Claude Code Interactive Capture
**Instead of manual copy-paste from ArcGIS Assistant:**
1. User configures element in Dashboard Designer UI
1. User saves dashboard
1. User tells Claude Code what they configured (natural language)
1. Claude Code fetches dashboard JSON via ArcGIS API
1. Claude Code diffs against previous snapshot
1. Claude Code extracts new/modified element JSON
1. Claude Code documents pattern with user’s description
1. Claude Code appends to capture log
### Benefits
- User stays in flow (no context switching to Assistant)
- Automatic diffing finds exactly what changed
- Version history via snapshots
- Sub-agent pattern preserves main conversation context
- Captures cross-references (dataset IDs, widget wiring)
### Capture Script Components Needed
```python
# dashboard_capture.py
- fetch_dashboard_json(gis, item_id)  # Get current state
- load_previous_snapshot()             # For diffing
- save_snapshot(data, description)     # Version history
- diff_dashboards(old, new)            # Find changes
- append_capture(widget_json, desc)    # Log to file
```
-----
## What to Capture per Element Type
For each element, document:
1. **Minimal viable JSON** - Bare bones to render
1. **Common configurations** - What you actually use
1. **Data binding patterns** - How it connects to layers
1. **Substitution points** - What typically needs swapping
1. **Gotchas** - Things that break or behave unexpectedly
### Variations Checklist
- [ ] Minimal/baseline config
- [ ] With custom formatting
- [ ] With Arcade expression
- [ ] With conditional formatting
- [ ] Wired to selector (filter target)
- [ ] As action source (triggers other widgets)
-----
## Priority Elements to Capture
### High Priority (Core municipal dashboard needs)
1. **Map element** - Not in Python API, must capture manually
1. **Table element** - New widget type, very useful for data
1. **Indicator** - Counts, stats, KPIs
1. **Serial Chart** - Trends, comparisons
1. **List** - Feature listings
1. **Data expressions** - Arcade FeatureSets for cross-layer analysis
1. **Category Selector** - Filtering
### Medium Priority
1. **Pie/Donut Chart**
1. **Gauge**
1. **Date Selector**
1. **Actions/wiring patterns**
1. **Advanced formatting** (Arcade styling)
### Lower Priority
1. **Rich Text**
1. **Embedded Content**
1. **Details panel**
1. **Mobile views**
1. **Custom themes**
-----
## Proposed Templates for Municipal Work
|Template                         |Key Elements                                                           |Common Substitutions                                                  |
|---------------------------------|-----------------------------------------------------------------------|----------------------------------------------------------------------|
|**Water System Status**          |Map, Indicators (breaks, pressure), List (alerts), Trend charts        |Water main layer, hydrant layer, service area polygon, client branding|
|**Sewer System Status**          |Map, Indicators (SSOs, blockages), Table (inspections), Charts         |Sewer main layer, manhole layer, CCTV table                           |
|**Infrastructure Prioritization**|Map (scored segments), Table (priority list), Score distribution charts|Analysis results layer, score field names                             |
|**Work Order Tracker**           |Map, List (open WOs), Status indicators, Date selector                 |Work order table, status field, assignee field                        |
-----
## Files Created So Far
1. **dashboard-json-capture-template.md**
- Manual capture log template (pre-automation approach)
- Still useful if not using Claude Code automation
- Contains checklist of variations to capture per element
1. **dashboard-automation-comparison.md**
- Research findings on Python API vs JSON
- Detailed capability matrix
- Publishing code examples
-----
## Next Steps
### Immediate
1. [ ] Draft SKILL.md with template-first decision tree
1. [ ] Draft substitution-guide.md with common patterns
1. [ ] Set up capture infrastructure (if using Claude Code approach)
1. [ ] Create test dashboard in ArcGIS Online for capture work
### Capture Phase
1. [ ] Build “golden” water system template in UI
1. [ ] Capture each element with variations
1. [ ] Document patterns in element-reference/
1. [ ] Validate by reconstructing dashboard from skill
### Validation
1. [ ] Test full workflow: template → substitution → deploy
1. [ ] Deploy to test client environment
1. [ ] Iterate on substitution-guide.md based on friction points
-----
## Open Questions
1. **Claude Code sub-agent pattern** - Need to design the exact prompt/handoff for JSON analysis sub-agent
1. **Snapshot storage** - Local files? Git? How to manage version history
1. **Template granularity** - One template per dashboard type, or composable template fragments?
1. **Field mapping complexity** - How to handle when source/target layers have very different schemas?
-----
## Reference Links
- [ArcGIS API for Python - Dashboard Module](https://developers.arcgis.com/python/latest/api-reference/arcgis.apps.dashboard.html) (deprecated)
- [ArcGIS Dashboards Documentation](https://doc.arcgis.com/en/dashboards/)
- [Data Expressions in Dashboards](https://doc.arcgis.com/en/dashboards/latest/get-started/create-data-expressions.htm)
- [Advanced Formatting](https://doc.arcgis.com/en/dashboards/latest/create-and-share/advanced-formatting.htm)
- [Dashboards Classic Retirement Announcement](https://www.esri.com/arcgis-blog/products/ops-dashboard/announcements/dashboards-classic-retiring)
-----
*This checkpoint captures the full project context as of January 3, 2026. Use this document to resume work in a new conversation or after context compaction.*