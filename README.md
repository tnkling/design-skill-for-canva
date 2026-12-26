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
