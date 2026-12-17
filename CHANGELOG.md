# Changelog

All notable changes to `ai-project-workflow` are documented here.

Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
This project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

- Added `TASK-FRESHNESS.md`: a pickup check before starting any task and a periodic sweep of open tasks, so tasks and docs are reassessed as the project advances. Docs reuse their `Verified:` line; task headers gain an optional `Checked against: branch@sha (date)` field.
- Added the optional creative review starter, offline HTML reporting, reusable project skill and automatic handoff rules.

## [1.4.0] - 2026-06-14

### Added in 1.4.0

- `VAULT-INTEGRATION.md` — optional, product-neutral companion convention for
  projects tracked in an external knowledge vault (e.g. Obsidian). Establishes the
  core rule that the vault is an orchestration layer downstream of the registry and
  project files, defines auto-managed vs. human-owned page zones, and lists a
  minimal conformance checklist for vault generators.
- `Knowledge Vault Link` section in `PROJECT-WORKFLOW-OVERLAYS.md` so an adopting
  project records its vault page and registry key as a delta (no core edits).

### Changed in 1.4.0

- Genericized two remaining product-flavored examples in shipped scaffolding:
  `dt-guard` → `arch-guard` and `TEMPLATE-PROMPT-DTS.md` → `TEMPLATE-PROMPT-<PROJECT>.md`
  in `PROJECT-WORKFLOW-OVERLAYS.md`, and reworded an "outside DTS" phrase in
  `ADOPTION-GUIDE.md` to "outside their original project." Provenance/attribution
  references to the source project are intentionally retained as honest lineage.

## [1.3.1] - 2026-06-11

### Changed in 1.3.1

- Clarified in `templates/starter-packs/README.md` that the assessment task templates are an intentional **lighter variant** of the canonical `TEMPLATE-TASK.md` (planning-critical sections + `Deliverables`, omitting heavier execution/closeout sections), replacing the inaccurate claim that they follow the full canonical shape. Documented how to graduate an assessment onto the full canonical template.

## [1.3.0] - 2026-06-11

### Added in 1.3.0

- Assessment starter pack under `templates/starter-packs/` with copy-ready task and prompt templates for:
  - repository review
  - root-cause investigation
  - SWOT assessment
  - code QA assessment
  - AI capability assessment (tools, MCP, skills, agents, workflows)

### Changed in 1.3.0

- Documented starter-pack usage in `README.md` and `ADOPTION-GUIDE.md`

## [1.2.0] - 2026-06-11

### Added in 1.2.0

- Portable, product-neutral Copilot workflow skills under `.github/skills/`:
  - `workflow-investigation`
  - `workflow-qa-evidence`
  - `workflow-docs-sync`

### Changed in 1.2.0

- Documented optional skill adoption path in `ADOPTION-GUIDE.md`
- Listed reusable skills in `README.md`

## [1.1.2] - 2026-06-11

### Added in 1.1.2

- Cross-platform automation-kit installer helpers:
  - `automation/install/install-workflow-kit.ps1`
  - `automation/install/install-workflow-kit.sh`

### Changed in 1.1.2

- Documented one-command installer usage in:
  - `automation/README.md`
  - `ADOPTION-GUIDE.md`
  - `README.md`

## [1.1.1] - 2026-06-11

### Fixed in 1.1.1

- NodeNext-compatible explicit `.js` import paths in automation files:
  - `automation/scripts/rename-done-tasks.ts`
  - `automation/src/__tests__/sync-task-index.test.ts`

### Changed in 1.1.1

- Clarified automation adoption instructions to prevent nested folder copy mistakes (`scripts/scripts` and `.githooks/.githooks`) in `automation/README.md`

## [1.1.0] - 2026-06-11

### Added in 1.1.0

- `headers/HEADER-REPORT.md` for task-output report documents
- `headers/HEADER-WORKFLOW.md` for reusable recurring workflow documents
- `templates/TEMPLATE-REPORT.md` for written audit/review/closeout outputs
- `templates/TEMPLATE-WORKFLOW.md` for repeatable process recipes with required outputs, evidence inputs, decision rules, and verification
- `automation/` optional workflow automation kit with genericized scripts, tests, and hooks
- `.github/workflows/workflow-automation-example.yml` as a portable CI example for the automation kit
- `examples/project-management/` runnable sample task/workflow/decision surfaces
- `DECISIONS-QUICKSTART.md` for lightweight decision-record bootstrapping
- `templates/TEMPLATE-WORKFLOWS-README.md` and `templates/TEMPLATE-DECISION-LOG.md` as extra adoption helpers

### Changed in 1.1.0

- Expanded the template README to document report/workflow surfaces and the default workflow naming convention
- Updated the taxonomy to recognize report and workflow output sub-types
- Updated the overlay doc so consuming projects can record project-specific workflow naming
- Refreshed the adoption guide to include the newer portable kernel and optional `reports/` / `workflows/` surfaces

### Notes

- The template remains a portable kernel. Repo-specific overlays, agent-routing schemes, and CI contracts still belong in the consuming project's overlay or local docs rather than in this base template.

## [1.0.0] - 2026-04-20

### Initial Release

Extracted and generalized from Decision Themes Studio's in-repo workflow-system v1.2.2 (2026-04-11).

### Added

- Document taxonomy with six categories (Intent / Canon / Questions / Decisions / Experiments / Outputs)
- Header templates for each document category (`headers/HEADER-*.md`)
- Task and prompt templates with independent numbering (`templates/TEMPLATE-*.md`)
- Monthly status tracking format (`templates/TEMPLATE-STATUS.md`)
- Task scope guidelines covering hierarchy, sizing, and when to split or combine
- Source intelligence management workflow for keeping multiple AI assistants in sync
- System operating agreement defining the stable contract for project work
- `PROJECT-WORKFLOW-OVERLAYS.md` — new overlay schema for per-project customization
- `ADOPTION-GUIDE.md` — step-by-step instructions for adopting the template
- AI Context Load Analysis section in task template for assessing context budget before implementation
- Completion reminder pattern pointing at project overlay for project-specific closeout steps

### Notable Design Choices

- **Monolithic + overlay distribution**: template files stay pure, each consuming project documents deltas in a single `PROJECT-WORKFLOW-OVERLAYS.md`. No tooling or substitution required at adoption time.
- **Package manager agnostic**: command examples use `<pm>` placeholders rather than assuming npm / pnpm / yarn.
- **Task-first or prompt-first**: both execution patterns are first-class; consuming projects choose in their overlay.
- **Provenance required on Outputs**: tasks and prompts must declare source (human / Claude / ChatGPT / Gemini / mixed); other categories optional.

### Attribution

The workflow system was proven over 40+ tasks across multiple phases of the Decision Themes Studio project before extraction. The underlying design — document taxonomy, PM gateway philosophy, task-prompt separation, source intelligence management — was authored in that environment and generalized here with identified DTS-specific content moved to the overlay pattern.
