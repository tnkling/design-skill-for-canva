# Choose how much to reuse

Asset reuse and private style preferences have separate permissions. A request to save a component grants no permission to profile the user's taste. Consult the visual taste guide only for relevant design principles or authorized preference notes.

Use the narrowest scope that satisfies the brief. Never require a catalog, stable artistic identity, subscription or sign-in to the project. The user's Canva permissions still apply.

| Request | Mode | What to do |
| --- | --- | --- |
| New invitation, no continuity requested | Fresh | Start from the brief and assets explicitly supplied for this request. Ignore prior styles and libraries. |
| 30 names, a coordinated suite or “keep these colors” | Project | Use the same approved components within this batch. Keep unrelated future jobs independent. |
| “Use my previous fox but make the rest modern” | Reference | Locate only that authorized source. Extract or reuse the fox in Canva, then create a new treatment for the rest. |
| “Save this alphabet for later” or “use my saved alphabet” | Library | Read or save selected entries in the specified private catalog. Only touch an explicitly authorized team folder. |

A direct request for variation overrides default consistency. Preserve the requested invariants and assign variations deliberately, e.g. three interchangeable corners in round-robin order. Reuse does not imply continuing a previous color scheme. Never auto-promote temporary assets. Project records help recovery and do not create a permanent library. Explain that completed uploads or saved designs can persist in the user's workspace. Never purge them automatically.

## Optional catalog

Use the user's local private folder or a Canva folder under their control. Store portable references, not copies of brand assets, credentials, signed URLs, direct customer data or local paths in public files. Confirm live permissions and actual asset identity before reuse. Workspace aliases are a guard against mistakes, not authentication. Never search all accounts to find a missing component. Use one writer per catalog.

Example commands run from the skill directory with the user's private path in CATALOG. Replace examples with verified IDs or local aliases. Create a catalog only on opt-in. Forget removes one index entry only and needs explicit instruction.

```sh
python3 scripts/library.py "$CATALOG" --workspace myshop init
python3 scripts/library.py "$CATALOG" --workspace myshop save holiday-v1 --kind alphabet --ref asset-alias --tags gingham red
python3 scripts/library.py "$CATALOG" --workspace myshop find gingham --details
python3 scripts/library.py "$CATALOG" --workspace myshop forget holiday-v1
```

Without local tools, use the equivalent private table of workspace, key, kind, reference, tags and rights status. Only publish intentionally contributed generic examples with explicit redistribution rights. The sample configurations in this project contain fictional content. Never collect users' projects centrally.
