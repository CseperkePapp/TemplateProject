# Creative review starter

An optional overlay for art direction, branding, illustration, stage design, storyboards, motion studies and other visual work. One offline HTML file is the review copy. The project keeps small editable records and original media. No MCP, build server, external font or account is required.

## Adopt once

From the target project root, run Python 3.10+ with the path to this pack's review.py. Use a clean destination for the first trial.

```sh
python /path/to/templates/starter-packs/creative-review/review.py init "Project name"
python creative-review/review.py add 01 "First concept"
python creative-review/review.py add 01B "Alternative route"
```

Initialization adds the automatic skill rule to the target AGENTS.md once and preserves existing instructions. This is a project rule for agents that read AGENTS.md. It does not install a personal plugin. An existing configuration is never reset. The original template stays independent. Point other assistants to creative-review/SKILL.md in their project rules.

## Edit one item

Set project title, subtitle, language, accent, labels and display order in creative-review/project.json. Keep IDs stable when reordering. Each items/ID folder contains a brief, private status, script, references, sources and versioned exports. Place review images in v01 and adapt item.json. Paths stay relative to this item. Change the version folder on revision.

```json
{
  "title": "First concept",
  "tag": "Opening sequence",
  "summary": "Compare the two compositions.",
  "publish": true,
  "links": [{"label": "Reference video", "url": "https://example.org/"}],
  "views": [
    {"label": "A", "file": "v01/a.jpg", "caption": "Wide framing"},
    {"label": "B", "file": "v01/b.png", "caption": "Closer framing"}
  ],
  "frames": [{"label": "01", "file": "v01/start.webp", "caption": "Opening frame"}],
  "notes": [{"heading": "Light", "text": "The window gradually brightens."}],
  "script": "script.txt"
}
```

Use empty arrays for unneeded groups and an empty script field to omit the script. An item without images can contain notes or a script. Only explicitly published items get chapters. Unpublished titles remain visible as planned entries, so remove confidential IDs from order. All included files and text are recoverable even when collapsed. Review exports must be suitable for sharing, including embedded metadata. External links are optional and require connectivity when opened.

## Run

```sh
python creative-review/review.py status
python creative-review/review.py check
python creative-review/review.py build
node creative-review/browser.cjs
python creative-review/review.py handoff 01 "Choose the framing" --checked "Offline review" --decision "Keep both options" --blocker "Awaiting selection" --sync "Local draft"
```

Open creative-review/Review.html directly or link to #item-01. The report is rebuilt from the data. Avoid editing the generated file. Check runs the build in memory, verifies basic image signatures and requires valid local paths. The optional browser test needs Node and Playwright with Chromium or CHROME_PATH. It checks display at 390 and 1440 pixels. Visual approval stays with the artist. Original bytes are embedded once per unique image. Use separate review exports for very large projects and retain full resolution originals.

For DOCX scripts, preview a selected inclusive zero-based paragraph range, then import into an empty script. This extracts text and line breaks only. Check tables, formatting and boundaries manually.

```sh
python creative-review/review.py docx source.docx 50 65
python creative-review/review.py docx source.docx 50 65 --id 01
```

Handoff replaces checks and blockers with those supplied and keeps the latest eight decisions. Repeat flags for multiple values. Keep all still-open blockers. Update DESIGN-MEMORY.md for lasting direction. Record private approvals in status.json. Nothing uploads or sends automatically. Follow the adopter's permissions and storage conventions.
