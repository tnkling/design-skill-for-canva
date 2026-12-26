# Canva Designer

Give an AI assistant instructions for building editable Canva designs, from Etsy invitations and printable planners to social graphics and matching collections. The assistant chooses how to split the artwork into layers, keeps customizable copy in native Canva text boxes, and checks the rendered pages when it has access.

## Quick start

**Want the assistant to work inside Canva?** Use an assistant with browser or computer control enabled. This download provides instructions. It cannot enable browser control, sign in or install an integration for you.

1. **Load the skill.** In Codex, install it as described below and start a chat with `$canva-designer`. In another assistant, attach [canva-designer.txt](canva-designer.txt) or paste its contents and say “Follow these instructions.” Use a private chat for private designs.
2. **Connect the right workspace.** Open [Canva](https://www.canva.com/) in the browser your assistant can control. Sign in yourself and select the intended team. Open your design or folder, or start from Home for a new project. If prompted, grant access only to the intended tab or session. If the assistant uses a separate browser, complete sign-in there when it hands control to you. Never paste passwords or security codes into chat.
3. **Describe the job.** Give the design title or authorized link, sizes, buyer plan and desired outputs. Say whether the assistant may edit a copy or should only inspect. Try the read-only example first.
4. **Check the handoff.** Expect the assistant to identify the workspace, explain what it could inspect and report actual results. If it cannot see the editor, a link alone will not give it control.

### Try a read-only check

> Follow Canva Designer. Use the open Canva tab. Confirm the design title and page count, then audit this invitation for Etsy buyers on Canva Free. They need to change the name and date and download PDF Print. Report premium and unknown items by page. Do not change, publish or share anything.

### Create and check a product

> Use the Canva editor to make a 5 × 7 inch editable invitation for Canva Free buyers. Use my uploaded fox artwork. Make separate A4 and US Letter print layouts. Inspect all three layouts and export the two print PDFs. Keep the master private and report any checks you could not complete.

| Access available | What to expect |
| --- | --- |
| Browser control | The assistant can operate the visible editor and inspect rendered pages within your permissions. |
| Official Canva connector only | The assistant can use the operations your host offers. Some layer details or buyer checks may remain unknown. |
| Chat only | Get a plan or manual checklist. Redacted screenshots support a limited visual review. |

### Test the buyer experience

Editable Etsy templates default to Free buyers. This is a guided audit using available tools. It cannot automatically identify every premium item from a screenshot or a seller's Pro account.

1. Use a separate authorized Canva Free workspace with no trial, paid team access or previous licenses covering the design. Confirm the plan. A private window alone does not establish this.
2. Open the actual template link from your buyer instructions. Confirm it creates a copy. Stop if it opens the master for editing.
3. Change each type of customizable field and test every advertised operation. Download every promised format and check every page for watermarks, substitutions or payment prompts. Repeat for each size.
4. Report the tested version, date and results without sharing private account details. Recheck after changes.

**Verified Free-compatible** requires a successful Free buyer test and a complete review. A clean seller-only review is **provisional**. Missing evidence stays **unverified**. A required payment or failed action is flagged separately. For premium templates, request a buyer disclosure. Finished PDFs are checked as files. A PDF containing a template link still needs the buyer test.

## Use as a skill

For assistants that load SKILL.md, place this repository in a skill directory named `canva-designer`. For a fresh Codex installation with the default skills path, run

```sh
git clone https://github.com/tnkling/canva-designer.git ~/.codex/skills/canva-designer
```

If the directory already exists, check your installed copy before updating. In Codex, invoke `$canva-designer` with your brief. Other hosts may use different installation methods. The [skill instructions](SKILL.md) and plain-text version share the same body.

## How it chooses a layout

| Buyer needs | Workflow |
| --- | --- |
| Consistent artwork across different formats | Asset-first by default. Reuse identical illustration files in each composition. |
| Personalization over one continuous scene | Keep the artwork together and layer editable text above it. |
| Independent control of individual parts | Use separate objects and verify any promised color controls. |

A movable illustration can still have fixed colors. The assistant should verify each promised customization before delivery and report any checks it could not perform.

## Connect Canva

Use the official Canva connection offered by your assistant. Sign in to your own account and review permissions. [Canva's Model Context Protocol server](https://www.canva.dev/docs/apps/mcp/) exposes tools to supported assistants. The host determines which tools are available. This project runs no server and installs no connector. Browser access is separate and helps with placement and visual review. Follow [Canva's MCP usage policy](https://www.canva.dev/docs/apps/mcp/usage-policy/).

## Try these workflows

- **Editable product** — Make a buyer-editable invitation and an instruction PDF linking to a template copy. Keep the master private.
- **Finished downloads** — Copy my existing print into A4 and US Letter. Export each as PDF Print and check page sizes. Keep the original unchanged.
- **File organization** — Audit my Etsy folder, suggest a structure by collection and product, and show duplicates before moving anything.

## Community Edition

Original project materials by [tnkling](https://github.com/tnkling) are available free under [Creative Commons Attribution 4.0 International](LICENSE). You can adapt, redistribute and sell the licensed materials with attribution. When sharing them, retain applicable notices, link to the license and indicate changes. Example credit for a modified copy follows.

> Adapted from [Canva Designer by tnkling](https://github.com/tnkling/canva-designer), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes include custom workflow instructions.

Future separately created Pro features may be offered under separate paid terms. No paid edition is included here. Those terms cannot withdraw the permissions already granted for this edition. See [rights and independence](DISCLAIMER.md) for design outputs and third-party materials.

[Privacy](PRIVACY.md) · [Security and private reports](SECURITY.md) · [Contributing](CONTRIBUTING.md)
