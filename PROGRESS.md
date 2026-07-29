# ArcGIS Dashboard Skill - Progress Tracker

## Infrastructure
- [x] UV venv created
- [x] Python scripts written (fetch, save, diff, push)
- [x] Skill skeleton created
- [x] Scripts verified working
- [x] Baseline snapshot captured (2026-02-05_161420_baseline-header-map-indicator.json)
- [x] Skill moved to `.claude/skills/arcgis-dashboards/` with YAML frontmatter
- [x] diff_snapshots.py fixed (was reading top-level keys instead of `desktopView.*`)

## Elements - Baseline Capture
- [x] Header
- [x] Map
- [x] Indicator
- [x] Table
- [x] Serial Chart
- [x] List (skeleton + configured with multi-field template)
- [x] Pie Chart
- [x] Gauge
- [x] Category Selector
- [ ] Number Selector (low priority, skipped for now)
- [x] Date Selector
- [x] Rich Text
- [x] Embedded Content
- [x] Details
- [ ] Sidebar (low priority, skipped for now)
- [x] Map Legend

**Status: 14 of 16 elements documented. Remaining 2 are low priority.**

## Sub-Agent Architecture (validated)
The orchestrator + sub-agent pattern works well for this project:
- **Browser Agent** (Playwright MCP): adds/configures elements, saves dashboard
- **Capture Agent** (Bash): runs save_snapshot.py + diff_snapshots.py
- **Writer Agent** (general-purpose): reads snapshots, writes element-reference docs
- Parallelizing writer + browser agents keeps throughput high

## Next Steps (for next session)

### Substitution Guide Assembly
- [ ] Writer Agent reads all element-reference files
- [ ] Identifies common substitution patterns across elements
- [ ] Writes `substitution-guide.md` with unified find-replace workflow

### Template Creation
- [ ] Extract full dashboard JSON (with all 11 elements) as template #1
- [ ] Mark substitution points in template
- [ ] Save to `templates/municipal-inspection-dashboard.json`
- [ ] Test: modify substitutions, push to a copy, verify rendering

### SKILL.md Decision Tree
- [ ] Read all element docs + substitution guide + template
- [ ] Write decision tree: "User wants X -> do Y"
- [ ] Cover: create from template, add element, modify element, wire actions

### Validation
- [ ] Push modified template to test dashboard
- [ ] Verify all elements render correctly
- [ ] Document edge cases

### Stretch Goals
- [ ] Actions/wiring between elements
- [ ] Data Expressions (Arcade)
- [ ] Layout & Positioning patterns
- [ ] Number Selector and Sidebar (if needed)

## Snapshots (chronological)
1. `2026-02-05_161420_baseline-header-map-indicator.json` - Starting point
2. `2026-02-05_162231_table-added-no-fields.json` - Table skeleton
3. `2026-02-05_162446_table-with-4-fields-configured.json` - Table configured
4. `2026-02-05_164424_serial-chart-skeleton.json` - Serial chart added
5. `2026-02-05_165644_list-skeleton.json` - List added
6. `2026-02-05_165910_pie-chart-skeleton.json` - Pie chart added
7. `2026-02-05_170905_list-configured-multifield.json` - List with multi-field template
8. `2026-02-05_171448_gauge-skeleton.json` - Gauge added
9. `2026-02-05_171924_category-selector-skeleton.json` - Category selector added
10. `2026-02-05_173257_date-selector-skeleton.json` - Date selector added
11. `2026-02-05_173739_rich-text-skeleton.json` - Rich text added
12. `2026-02-05_173959_embedded-content-skeleton.json` - Embedded content added
13. `2026-02-05_174232_map-legend-skeleton.json` - Map legend added
14. `2026-02-05_175157_details-skeleton.json` - Details added (final state)
