# Canva Designer

Give an AI assistant instructions for building editable Canva designs, from Etsy invitations and printable planners to social graphics and matching collections. The assistant chooses how to split the artwork into layers, keeps customizable copy in native Canva text boxes, and checks the rendered pages when it has access.

## Use in a chat

Open [the plain-text instructions](canva-designer.txt), copy the full text into a chat such as Gemini, Claude or ChatGPT, and add your brief at the end. You can also attach the file and ask the assistant to follow it. For example,

> Follow Canva Designer to build a 5 × 7 inch woodland baby shower invitation and matching 2 × 3 inch favor tags in Canva. Reuse the same illustrated fox. Keep the name, date and RSVP editable. Check the invitation with a long name and tell me what you verified.

**Access matters.** The prompt supplies instructions. It cannot grant Canva access, browser control or image generation. With browser control, the assistant should work directly in Canva. An integration with editing and preview tools can also support the workflow. A text-only chat can prepare a layout plan and asset prompts. Confirm what the assistant actually edited and inspected.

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
