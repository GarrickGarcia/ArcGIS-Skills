# ArcGIS Dashboard Skill Development - Workflow Guide

**Purpose:** This document defines the iterative workflow for developing a Claude skill that constructs ArcGIS Dashboard JSON definitions. It serves as the architectural blueprint for context-heavy development sessions, agent spawning, and context window refreshes.

**Last Updated:** January 5, 2026

---

## Project Overview

### Goal
Build a Claude skill enabling natural language dashboard creation:
> "Make a dashboard with this map, an indicator counting manholes, and a chart showing inspections by month"

### Why JSON Manipulation
- Python `arcgis.apps.dashboard` module is **deprecated/removed**
- No official programmatic API for new ArcGIS Dashboards
- JSON manipulation is the only viable path
- Template-first approach handles 80%+ of use cases

### Key Constraint
Dashboard element **positioning/moving** cannot be reliably automated via browser. Layout adjustments will be handled via JSON manipulation after initial element configuration.

---

## Development Workflow Architecture

### Two-Phase Approach

**Phase 1 (Manual):** User experiments with positioning, Claude assists with fetch/diff scripts
**Phase 2+ (AI-Driven):** Claude uses Chrome MCP for configuration, applies positioning knowledge as needed

### The Core Loop (Phase 2+)

```
+------------------+     +-------------------+     +------------------+
|  Configure via   | --> |  Fetch JSON &     | --> |  Analyze Diff &  |
|  Chrome MCP      |     |  Save Snapshot    |     |  Document Pattern|
+------------------+     +-------------------+     +------------------+
        ^                                                   |
        |                                                   v
        +<-------------- Iterate/Refine <------------------+
                               |
                               v
                  +------------------------+
                  | Apply Positioning via  |
                  | JSON (if needed)       |
                  +------------------------+
```

### Phase 1 Workflow (Manual - Positioning Research)

1. **User Makes Positioning Change**
   - Move, stack, group, or dock elements in Dashboard Designer
   - Save the dashboard

2. **Fetch and Diff**
   - Run `fetch_dashboard.py` to capture JSON
   - Run `diff_snapshots.py` to see what changed

3. **Document Layout Pattern**
   - Record how rows, columns, groups, docking work
   - Build `element-reference/layout.md`

### Phase 2+ Workflow (AI-Driven - Element Configuration)

1. **Configure Element via Chrome MCP**
   - Claude adds/modifies dashboard elements
   - Configure properties, data bindings, styling via UI
   - Save the dashboard

2. **Fetch Current JSON State**
   - Run capture script to get dashboard JSON from ArcGIS API
   - Save as timestamped snapshot

3. **Diff Against Previous State**
   - Compare new JSON to last snapshot
   - Identify exactly what changed

4. **Document the Pattern**
   - Extract the relevant JSON structure
   - Note which properties are configurable vs. auto-generated
   - Identify substitution points (IDs, field names, titles)
   - Document in appropriate element-reference file

5. **Apply Positioning (Optional)**
   - If element needs repositioning, use JSON manipulation
   - Apply patterns learned in Phase 1
   - Keep dashboard clean and editable in configurator

6. **Test Understanding**
   - Modify JSON directly to verify understanding
   - Push changes back to dashboard
   - Validate rendering matches expectations

---

## Phase 0: Infrastructure Setup

### Required Components

1. **Test Dashboard**
   - Item ID: `76d584ab867347e7bfb7b74e68936db3`
   - URL: `https://abonmarche.maps.arcgis.com/apps/dashboards/76d584ab867347e7bfb7b74e68936db3`
   - Purpose: Sandbox for all capture experiments

2. **Capture Scripts** (to be developed)
   ```
   scripts/
   ├── fetch_dashboard.py      # Get JSON from ArcGIS API
   ├── save_snapshot.py        # Version snapshots with timestamps
   ├── diff_snapshots.py       # Compare two snapshots
   └── push_dashboard.py       # Update dashboard from JSON
   ```

3. **Snapshot Storage**
   ```
   snapshots/
   ├── YYYY-MM-DD_HHMMSS_description.json
   └── ...
   ```

4. **Chrome MCP Access**
   - Tab group configured for dashboard editing
   - Automation capabilities: add elements, configure, resize, save
   - Limitation: element repositioning requires JSON approach

---

## Phase 1: Layout & Positioning Research (Manual)

**Priority: FIRST - Before documenting any elements**
**Approach: MANUAL iteration by user, not AI-driven**

### Objective
Understand how dashboard layout/positioning is represented in JSON so we can:
1. Adjust element positions programmatically when needed
2. Build templates with correct layout structures
3. Apply layout fixes via JSON when Chrome MCP can't handle repositioning

### Why Manual First
- Positioning is complex with many variables (docking, grouping, stacking, sizing)
- Chrome MCP cannot reliably move/reposition elements
- Human experimentation is faster for discovering patterns
- Once understood, knowledge can be applied programmatically

### Research Activities (User-Driven)
The user will manually experiment with:
- **Moving elements** - drag to different positions
- **Stacking elements** - vertical/horizontal arrangements
- **Grouping elements** - creating element groups
- **Docking parameters** - left, right, top, bottom, fill behaviors
- **Sizing** - percentages, fixed widths, responsive behavior

### Methodology
1. User makes positioning change in Dashboard Designer UI
2. Run `fetch_dashboard.py` to capture new JSON state
3. Run `diff_snapshots.py` to see exactly what changed
4. Document pattern in `element-reference/layout.md`
5. Repeat for each positioning scenario

### Expected Outputs
- `element-reference/layout.md` - Layout/positioning schema documentation
- Understanding of how rows, columns, groups, and docking work in JSON
- Foundation for applying layout adjustments programmatically

---

## Phase 2: Element Capture & Documentation (AI-Driven)

**Approach: Claude uses Chrome MCP for iterative configuration**

After positioning is understood, Claude takes over the iterative process:
1. Claude uses Chrome MCP to add/configure dashboard elements
2. Claude saves the dashboard
3. Claude fetches JSON and documents patterns
4. If needed, Claude applies positioning adjustments via JSON (using Phase 1 knowledge)

### Process Per Element Type

For each element (Indicator, Map, Chart, etc.):

1. **Baseline Capture**
   - Add element with minimal configuration
   - Fetch JSON, document "bare minimum" structure

2. **Configuration Variations**
   - Add data binding (layer, field)
   - Add formatting (colors, labels)
   - Add Arcade expressions
   - Add conditional formatting
   - Capture diff after each change

3. **Interaction Patterns**
   - Wire as filter target (receives selections)
   - Wire as action source (sends selections)
   - Capture action/event JSON structures

4. **Document in Element Reference**
   - Minimal viable JSON
   - Property reference table
   - Substitution points (what to swap for reuse)
   - Common gotchas

### Element Priority

| Priority | Elements | Rationale |
|----------|----------|-----------|
| High | Layout, Map, Indicator, Table | Core to all dashboards |
| High | Serial Chart, List, Category Selector | Common municipal needs |
| Medium | Pie Chart, Gauge, Date Selector | Useful but not universal |
| Medium | Actions/Wiring, Data Expressions | Cross-cutting concerns |
| Lower | Rich Text, Embedded Content, Themes | Nice-to-have |

---

## Phase 3: Template Development

### After Element Documentation Complete

1. **Build Complete Dashboard in UI**
   - Water System Status template
   - Include all common element types
   - Wire interactions between elements

2. **Extract as Template**
   - Fetch final JSON
   - Document all substitution points
   - Create `templates/water-system-status.json`

3. **Test Template Workflow**
   - Clone template JSON
   - Substitute layer IDs, field names, titles
   - Push to new dashboard item
   - Validate all elements render correctly

4. **Create Substitution Guide**
   - Document substitution patterns
   - Build `substitution-guide.md`

---

## Phase 4: Skill Assembly

### Skill File Structure
```
.claude/skills/arcgis-dashboards/
├── SKILL.md                      # Entry point with YAML frontmatter + decision tree
├── templates/
│   ├── water-system-status.json
│   ├── sewer-system-status.json
│   └── ...
├── substitution-guide.md         # How to swap IDs, fields, titles
├── element-reference/
│   ├── _index.md                 # Quick lookup
│   ├── layout.md                 # Positioning/structure
│   ├── indicator.md
│   ├── map.md
│   ├── table.md
│   ├── serial-chart.md
│   ├── list.md
│   ├── selectors.md
│   ├── data-expressions.md
│   └── actions-wiring.md
└── examples/
    └── ... (example JSON snippets)
```

### SKILL.md Decision Tree
```
User Request
    |
    v
Is this a standard dashboard type?
    |-- Yes --> Load template, apply substitutions
    |-- No  --> What modifications needed?
                    |-- Add element --> Consult element-reference/
                    |-- Change layout --> Consult layout.md
                    |-- Custom logic --> Consult data-expressions.md
```

---

## Agent & Context Management

### Phase 1 Support (Manual Positioning Research)
During Phase 1, Claude assists but does not drive:
- Develop fetch/diff scripts when requested
- Run scripts to capture and diff JSON
- Help analyze diffs and document patterns
- User performs all UI positioning changes

### When to Spawn Subagents (Phase 2+)

| Task | Agent Type | Context Needed |
|------|------------|----------------|
| JSON diff analysis | Explore | Two snapshot files |
| Element documentation | General | Current JSON + element type |
| Script development | General | API docs + existing scripts |
| Skill file writing | General | Element docs + templates |

### Context Refresh Protocol

When starting a new conversation or refreshing context:

1. **Read this file first** (`WORKFLOW-GUIDE.md`)
2. **Check current phase** - Where are we in the process?
3. **Review recent snapshots** - What was last captured?
4. **Check TODO tracker** - What's the immediate next task?

### Key Files to Load
- `WORKFLOW-GUIDE.md` - This document (process architecture)
- `DraftProjectPlan.md` - Original research and rationale
- Latest snapshot in `snapshots/` - Current dashboard state
- Relevant `element-reference/*.md` - If working on specific element

---

## Supporting Scripts Reference

### fetch_dashboard.py
```python
# Fetches dashboard JSON from ArcGIS Online
# Usage: python fetch_dashboard.py <item_id> [output_file]
# Requires: ArcGIS API for Python, authentication configured
```

### save_snapshot.py
```python
# Saves current dashboard state with timestamp
# Usage: python save_snapshot.py <item_id> "description of changes"
# Creates: snapshots/YYYY-MM-DD_HHMMSS_description.json
```

### diff_snapshots.py
```python
# Compares two snapshot files, outputs changes
# Usage: python diff_snapshots.py <old.json> <new.json>
# Outputs: Structured diff showing added/modified/removed elements
```

### push_dashboard.py
```python
# Updates dashboard from local JSON file
# Usage: python push_dashboard.py <item_id> <json_file>
# WARNING: Can break dashboard if JSON is malformed
```

---

## Browser Automation Capabilities

### What Works (Chrome MCP)
- Adding elements via UI
- Configuring element properties
- Setting data bindings
- Resizing panels (drag splitter edges)
- Saving dashboard
- Taking screenshots for documentation

### What Doesn't Work Reliably
- Moving/repositioning elements (hover-menu dependent)
- Complex drag-to-snap operations

### Workaround
Use JSON manipulation for positioning after initial element setup in UI.

---

## Success Criteria

### Phase 1 Complete When:
- User has manually tested: moving, stacking, grouping, docking
- Layout/positioning JSON schema documented in `element-reference/layout.md`
- Patterns understood well enough to apply via JSON when needed

### Phase 2 Complete When:
- All high-priority elements documented
- Each has minimal JSON + property reference
- Substitution points identified for each

### Phase 3 Complete When:
- At least one complete template created
- Template successfully cloned and deployed
- Substitution workflow validated end-to-end

### Phase 4 Complete When:
- SKILL.md provides clear decision tree
- Claude can create basic dashboard from natural language
- Template + modification workflow both functional

---

## Quick Reference

### Test Dashboard
- **Item ID:** `76d584ab867347e7bfb7b74e68936db3`
- **Edit URL:** `https://abonmarche.maps.arcgis.com/apps/dashboards/76d584ab867347e7bfb7b74e68936db3#mode=edit`

### Current Test Elements
- Header: "Test Auto Create Dashboard"
- Map: "Test Auto Create Dash Map" (manhole inspection layer)
- Indicator: Count of 808 manholes

### Repository Structure
```
ArcGIS-Skills/
├── WORKFLOW-GUIDE.md          # This file
├── DraftProjectPlan.md        # Original research
├── scripts/                   # Python utilities
├── snapshots/                 # JSON version history
├── .claude/skills/arcgis-dashboards/  # The skill being built
└── docs/                      # Additional documentation
```

---

*This workflow guide should be the first document loaded when resuming work on this project. It provides the architectural context needed to continue development regardless of conversation history.*
