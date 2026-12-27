# Contributing

Open a pull request with the problem, a synthetic example and a description of the checks performed. Edit SKILL.md and the guides in references. Run `python3 scripts/build-portable.py` to refresh canva-designer.txt. Avoid hand-editing the generated edition. Test the requested workflow and a case with missing permissions. Use disposable designs only with authorization.

Submit only material you have the right to share under [CC BY 4.0](LICENSE). By contributing you agree to license your contribution under those terms. You retain your rights. No exclusive rights are transferred. Keep secrets, client data, private links, proprietary templates and unlicensed assets out of commits and screenshots. Report vulnerabilities [privately](SECURITY.md).

## Checks

Run in a disposable Python 3.10+ environment. ReportLab and Pillow are only needed to create synthetic test fixtures.

```sh
python3 -m pip install 'pypdfium2>=5.16,<6' reportlab pillow
python3 scripts/build-portable.py --check
python3 -m unittest discover -s tests -v
```

For routing changes, dry-run a narrow edit of an existing A5 page, a new multi-size collection, a digital-only export and a read-only audit without Free access. Check that no extra variants or unauthorized copies are created and that buyer status reflects the evidence.
