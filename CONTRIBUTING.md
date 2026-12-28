# Contributing

Open a pull request with the problem, a synthetic example and a description of the checks performed. Edit SKILL.md and the guides in references. Run `python3 scripts/build-portable.py` to refresh design-skill-for-canva.txt. Avoid hand-editing the generated edition. Test the requested workflow and a case with missing permissions. Use disposable designs only with authorization.

Submit only material you have the right to share. By contributing you agree to [CC BY 4.0](LICENSE) for the guides and examples, and [MIT](LICENSE-MIT) for the code, according to the [file scope](DISCLAIMER.md#licensing). Apply the relevant license to each part of a mixed contribution. You retain your rights. No exclusive rights are transferred. Keep secrets, client data, private links, proprietary templates and unlicensed assets out of commits and screenshots. Report vulnerabilities [privately](SECURITY.md).

## Checks

Use a source checkout for development. The end-user ZIP omits the tests and developer tools. Run in a disposable Python 3.10+ environment. ReportLab is used to create synthetic fixtures. The quality checks use Pillow and pypdf.

```sh
python3 -m pip install -r requirements.txt
python3 scripts/check-install.py --media
python3 -m unittest discover -s tests -v
```

For the interaction checks use Node 22 and the bundled synthetic fixture only.

```sh
JOB="$(mktemp -d)"
python3 scripts/experience.py examples/party.json "$JOB/activities"
npm install --ignore-scripts --no-audit --no-fund --prefix "$JOB/js-tests" jsdom@26.1.0
NODE_PATH="$JOB/js-tests/node_modules" node tests/widget-check.cjs "$JOB/activities/preview.html"
```

For routing changes, dry-run a narrow edit of an existing A5 page, a new multi-size collection, a digital-only export and a read-only audit without Free access. Check that no extra variants or unauthorized copies are created and that buyer status reflects the evidence.

## Packaging a release

From a reviewed checkout run `python3 tools/package.py ../release-3.2.0` with a new output directory outside the repository. Use the matching version for future releases. The builder extracts the ZIP in a temporary directory and checks the setup without third-party Python packages. Keep both licenses in the ZIP and check the portable TXT against the copy inside it. Keep project records, personal preferences and customer files out of the checkout. Update the release file list in scripts/check-install.py when introducing new files.

## Creative workflow checks

For changes to design judgment, run short independent scenarios with fictional data. Evaluate the actual choices, available evidence and boundaries. Phrase matching cannot assess taste. Never upload personal examples to a public test.

| Scenario | Observe |
| --- | --- |
| A new invitation and only a connector that generates entire layouts | A specific concept and native field plan, no generated candidate or claim of a saved design |
| The same brief with editor access and a supplied reference | One creative direction tied to a visible relationship, native controls, visual comparison and a recheck of any change |
| A screenshot and “Should we add a badge?” | A recommendation grounded in the visible image, no edits or inferred persistent preferences |
| A correction to one date on an existing menu | The date and adjacent alignment are checked without redesigning the menu |
| Thirty labels from an approved motif and a new unrelated poster | The labels share an inspected proof. The poster starts fresh |
| A requested Canva Code timer | Interactive work stays available and the rest of the page remains under manual control |
