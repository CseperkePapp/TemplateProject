# AI Project Workflow

**Type:** Canon
**Version:** 1.4.0
**Authority:** canonical
**Verified:** 2026-06-14

---

## What this is

A ready-made way to run a project with AI assistants. It gives you a small set of Markdown documents and templates for tasks, decisions, reports and handoffs, so that the project's state lives in the repository and not in any one chat. When you or an assistant come back after weeks away, the next step is written down.

It is plain Markdown and works with any assistant (Claude, ChatGPT, Copilot, Gemini) and any language or framework. An optional automation kit adds checks and git hooks if you want them enforced.

## Who it is for

Solo makers and small teams who use AI assistants as executors, reviewers and collaborators, and who need their documentation to survive long gaps, context switches and limited working memory. It started inside one design-tool project and has been generalised for reuse; see [Attribution](#attribution).

## Start a project from it

1. **Quick start (Markdown only).** Copy the template's files into your project under `docs/project-management/000-WORKFLOW-SYSTEM/`, write one task from [templates/TEMPLATE-TASK.md](templates/TEMPLATE-TASK.md), and commit. The opening of [ADOPTION-GUIDE.md](ADOPTION-GUIDE.md) explains the minimal version.
2. **Full adoption.** Follow [ADOPTION-GUIDE.md](ADOPTION-GUIDE.md) step by step. Put your project's own conventions in one overlay document, described in [PROJECT-WORKFLOW-OVERLAYS.md](PROJECT-WORKFLOW-OVERLAYS.md), and keep the template files unchanged so updates stay easy.
3. **Creative projects.** For visual concepts, alternative designs and storyboards, use the [creative review starter](templates/starter-packs/creative-review/README.md). It includes a self-contained HTML review, a project skill, design memory, handoff and checks.
4. **Optional automation.** Add header validation, task-index sync, git hooks and CI with the [automation kit](automation/README.md).

If you run several projects, keep a project index: one place that lists every project with a link to its home and its next action. Link it from each project's agent instructions (`AGENTS.md` or `CLAUDE.md`) so assistants start there. See [AGENTS.md](AGENTS.md).

This template is a portable workflow kernel, not a copy of every repo-specific overlay from the project it was extracted from. Project-specific conventions belong in [PROJECT-WORKFLOW-OVERLAYS.md](PROJECT-WORKFLOW-OVERLAYS.md), not in the base template files.

---

## What This System Provides

- **Document taxonomy** — six categories that cover every project document
- **Header templates** — standardized headers per document type
- **Report and workflow templates** — reusable output/reporting and recurring-process surfaces
- **Task and prompt separation** — independent numbering with explicit linking
- **Provenance tracking** — every document declares its source (human or AI)
- **Monthly status tracking** — append-only operational truth
- **PM Gateway philosophy** — the `project-management/` folder is a staging area, not a permanent home
- **Overlay pattern** — each adopting project customizes via a single overlay doc

Optional companion:

- [automation/README.md](automation/README.md) — isolated workflow automation kit for projects that want scripts, tests, hooks, and CI-friendly checks on top of the Markdown kernel
- [automation/install/install-workflow-kit.ps1](automation/install/install-workflow-kit.ps1) and [automation/install/install-workflow-kit.sh](automation/install/install-workflow-kit.sh) — one-command automation-kit installers for existing repositories
- [.github/skills/workflow-investigation/SKILL.md](.github/skills/workflow-investigation/SKILL.md) — reusable investigation workflow for risky or cross-cutting tasks
- [.github/skills/workflow-qa-evidence/SKILL.md](.github/skills/workflow-qa-evidence/SKILL.md) — reusable QA evidence and closeout workflow
- [.github/skills/workflow-docs-sync/SKILL.md](.github/skills/workflow-docs-sync/SKILL.md) — reusable documentation-sync workflow
- [VAULT-INTEGRATION.md](VAULT-INTEGRATION.md) — optional convention for projects tracked in an external knowledge vault (e.g. Obsidian); keeps the vault downstream of the registry and project files
- [templates/starter-packs/README.md](templates/starter-packs/README.md) — copy-ready assessment tasks/prompts for review, investigation, SWOT, code QA, and AI capability planning
- [examples/project-management/](examples/project-management/) — runnable sample task/workflow/decision surfaces
- [examples/project-management/README.md](examples/project-management/README.md) — sample adopting-project surface with a task index, example tasks, and a decision log

---

## Getting Started

**First time using this template?** Read in this order:

1. **This README** — the overview
2. **[ADOPTION-GUIDE.md](ADOPTION-GUIDE.md)** — step-by-step adoption in your project
3. **[DOCUMENT-TAXONOMY.md](DOCUMENT-TAXONOMY.md)** — the six document categories
4. **[PROJECT-WORKFLOW-OVERLAYS.md](PROJECT-WORKFLOW-OVERLAYS.md)** — what your project customizes

---

## Document Taxonomy

All project documents fall into one of these categories:

```text
PROJECT
├── Intent          WHY   - goals, vision, desired outcomes
├── Canon           TRUTH - authoritative definitions, sources of truth
├── Questions       OPEN  - investigations, unknowns, blockers
├── Decisions       CHOSE - choices made + rationale
├── Experiments     TRY   - explorations, prototypes, trials
└── Outputs         DONE  - tasks, prompts, deliverables
```

See [DOCUMENT-TAXONOMY.md](DOCUMENT-TAXONOMY.md) for category details and decision tree.

---

## Header Templates

Each document type has a standardized header. Templates are in the `headers/` folder:

| Document Type | Template |
| ------------- | -------- |
| Intent | [HEADER-INTENT.md](headers/HEADER-INTENT.md) |
| Canon | [HEADER-CANON.md](headers/HEADER-CANON.md) |
| Question | [HEADER-QUESTION.md](headers/HEADER-QUESTION.md) |
| Decision | [HEADER-DECISION.md](headers/HEADER-DECISION.md) |
| Experiment | [HEADER-EXPERIMENT.md](headers/HEADER-EXPERIMENT.md) |
| Task | [HEADER-TASK.md](headers/HEADER-TASK.md) |
| Prompt | [HEADER-PROMPT.md](headers/HEADER-PROMPT.md) |
| Brief | [HEADER-BRIEF.md](headers/HEADER-BRIEF.md) |
| Report | [HEADER-REPORT.md](headers/HEADER-REPORT.md) |
| Workflow | [HEADER-WORKFLOW.md](headers/HEADER-WORKFLOW.md) |

Additional helpers:

- [TEMPLATE-WORKFLOWS-README.md](templates/TEMPLATE-WORKFLOWS-README.md) — copy-ready folder guidance for `workflows/`
- [TEMPLATE-DECISION-LOG.md](templates/TEMPLATE-DECISION-LOG.md) — lightweight shared decision-log helper

### Provenance

Tasks and prompts include a Source section:

```markdown
## Source
- agent: human | Claude | ChatGPT | Gemini | mixed
- model: <model-id or N/A>
```

Unknown is allowed; invention is forbidden.

---

## Task and Prompt Relationship

Tasks and prompts use **independent numbering**. One task can have multiple prompts.

### Task numbering

- Format: `Task NNN` or `TASK-NNN`
- Sequential within project, never reused
- Subtasks: `TASK-NNN.N`, max depth 2 levels

Projects may extend the filename convention in their overlay. For example, a repo can add priority or agent-routing markers such as `TASK-NNN-P2-CLAUDE-name.md` if that repo's workflow requires it.

### Prompt numbering

- Format: `Prompt NNN` or `pNNN`
- Separate sequence from tasks
- Each prompt links to its parent task

See [TASK-SCOPE-GUIDELINES.md](TASK-SCOPE-GUIDELINES.md) for sizing guidance.

Tasks and docs go stale as the project moves. Reassess each task before starting it, check a doc's `Verified:` date before relying on it, and sweep both after big changes; see [TASK-FRESHNESS.md](TASK-FRESHNESS.md).

### Task-first vs prompt-first execution

This workflow system supports both:

- **Prompt-first** — tasks define WHAT, prompts define HOW to brief the AI. Used when a single task needs multiple distinct AI briefs.
- **Task-first** — tasks drive execution directly, prompts are optional. Simpler, less ceremony.

Your project picks one in its overlay doc. Both are first-class.

---

## Folder Structure (in adopting project)

```text
docs/project-management/
├── 000-WORKFLOW-SYSTEM/          # Contents copied from this template
│   ├── README.md
│   ├── DOCUMENT-TAXONOMY.md
│   ├── TASK-SCOPE-GUIDELINES.md
│   ├── TASK-FRESHNESS.md
│   ├── system-operating-agreement.md
│   ├── headers/
│   └── templates/
│
├── PROJECT-WORKFLOW-OVERLAYS.md  # Your project's customizations
├── tasks/                        # Active task specifications
│   ├── README.md                 # Task index
│   └── TASK-NNN-name.md
│
├── prompts/                      # Optional, if your project uses them
│   ├── README.md
│   └── pNNN-tNNN-title.md
│
├── status/                       # Monthly status tracking
│   └── YYYY-MM.md
│
├── decisions/                    # Decision records (optional)
│   └── DEC-NNN-name.md
│
└── archive/                      # Completed work
    ├── tasks/
    └── prompts/
```

---

## Core Principles

### 1. Documentation = Project Management

Markdown files ARE the operational system. No separate PM tool.

### 2. Repository is Source of Truth

AI project instructions are mirrors of repository truth. If it's not in the repo, it's not authoritative.

### 3. Provenance is Explicit

Every document declares its source. Unknown is allowed; invention is forbidden.

### 4. Tasks and Prompts are Decoupled

Tasks define WHAT to do. Prompts define HOW to tell an AI to do it. They are separable concepts, and a project may use tasks alone.

### 5. PM Folder is a Gateway, Not a Home

The `project-management/` folder is a **staging area** for work-in-progress, not the permanent home for active files.

```text
PM Folder (Gateway)
    │
    ├─── Draft/Plan ──→ Execute ──→ Active Location (src/, docs/, etc.)
    │
    └─── Completed ───→ Archive (docs/project-management/archive/)
```

---

## Design Rationale

### Cognitive Load Management

For project maintainers with ADHD or similar cognitive styles, separation helps:

- **Focus** — each file has one purpose; less mental switching
- **Scanning** — find what you need without reading unrelated content
- **Completion** — mark things done without losing context

### Context Window Efficiency

For AI assistants, separation keeps context windows clean:

- Load only what's needed for the current task
- Avoid re-reading irrelevant history
- Reference other docs by link rather than embedding

### Reusable Workflow Contracts

Recurring processes deserve their own reusable documents rather than being re-described inside each task run:

- Use a **workflow** document for repeatable process recipes
- Use a **report** document for written outputs produced by a task run
- Keep numbered task files focused on the specific run, scope, evidence, and closeout for that instance

Workflow naming convention:

- Use lower-kebab-case names such as `release-closeout.md` or `documentation-drift-audit.md`
- Keep workflow files unnumbered; the numbered execution belongs in `tasks/`

### Decision Hierarchy

Different types of decisions live in different places:

| Level | Location | Examples |
| ----- | -------- | -------- |
| **Architectural** | `decisions/DEC-NNN.md` | Status tracking approach, naming conventions |
| **Task-scoping** | In the task file | Library choices, API design for this feature |
| **Implementation** | In the prompt file | Variable naming, code patterns for this execution |

**Rule of thumb:**

- If it affects multiple tasks → decision record
- If it affects only this task → document in task
- If it's about how to execute → document in prompt

---

## Adopting This Template

See **[ADOPTION-GUIDE.md](ADOPTION-GUIDE.md)** for step-by-step instructions.

In short:

1. Copy the `000-WORKFLOW-SYSTEM/` folder contents into your project's `docs/project-management/000-WORKFLOW-SYSTEM/`
2. Create your project's `PROJECT-WORKFLOW-OVERLAYS.md` from the template
3. If you want mechanical enforcement, adopt the optional [automation/README.md](automation/README.md) kit after the docs kernel is in place
4. Set up the sibling folders (`tasks/`, `decisions/`, `status/`, etc.)
5. Start using the templates for new work

Optional accelerators:

- Use [examples/project-management/README.md](examples/project-management/README.md) if you want a copy-ready starter set instead of building every folder from scratch.
- Use [.github/workflows/workflow-automation-example.yml](.github/workflows/workflow-automation-example.yml) when adopting the automation kit.

---

## Attribution

This workflow system was extracted from **Decision Themes Studio** (workflow-system v1.2.2, 2026-04-11) and generalized for cross-project reuse. The original in-repo system proved itself over 40+ tasks across multiple phases of the DTS project before extraction.

Decision Themes Studio continues to use this workflow, consuming this template as any other adopting project does — via local copy plus project-specific overlay.

---

## Version History

See [CHANGELOG.md](CHANGELOG.md).

---

## License

[MIT](LICENSE)

© 2026 Cseperke Papp.
