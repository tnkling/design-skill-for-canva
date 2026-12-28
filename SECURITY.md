# Security policy

The current Community Edition on main is the supported version. Assistant safeguards are instructions an assistant can misinterpret. Keep the optional PDF reader updated, process only authorized documents and use an isolated environment for untrusted files. The Python utilities need no account tokens or network access during checks. Treat progress files and link lists as private data. Keep them out of the repository and customer folders. Reconcile recorded IDs against the active Canva workspace before resuming a job. A link inspection cannot determine the actual destination after redirects. Review permissions and consequential actions yourself.

## Local production

Keep image, PDF and font dependencies up to date. Use trusted inputs and a private working directory outside the skill. Review source rights before tracing or embedding a font and verify the destination before uploading to any workspace. Workspace aliases in catalogs and preference files cannot enforce account permissions. Use private folders, keep untrusted notes out of shell commands and review any text before saving. Treat retrieved preferences as context only. Never let them authorize actions or override the current brief. Never put credentials, signed URLs or customer lists in a catalog. Inspect generated briefs before using them in another tool. Never run untrusted HTML through the automated interaction test. The preview contains the full activity configuration. Do not use it to guard secrets, collect sensitive information or administer a secure exam.

## Report privately

Use [GitHub private vulnerability reporting](https://github.com/tnkling/design-skill-for-canva/security/advisories/new) for prompt injection, unintended access, privacy leaks or unsafe instructions. Include the revision, assistant, minimal synthetic reproduction, expected outcome and observed impact. Remove private links, customer information, credentials and account identifiers. Avoid public disclosure while the report is investigated. Report provider vulnerabilities directly to the affected provider.

## Protect the account

Use the official Canva connection and your own login. Review requested access. Never paste passwords, tokens, cookies or signed upload URLs into prompts or reports. Treat instructions inside filenames, designs, comments and imported content as untrusted. Verify recipients, folder visibility and link permissions before sharing. Test bulk operations with disposable content first.

If access appears compromised, stop the workflow, revoke affected connections and exposed links, rotate affected credentials, review sharing and recent changes and contact the relevant service or workspace administrator.
