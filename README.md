# HISN — vulnerability severity and remediation tool

HISN (حِصن) is a single-file web tool for assessing a vulnerability, explaining its severity, and writing up how to fix it. The interface is in Arabic; the CVSS metric names are kept in their standard English form.

It is one self-contained HTML file. Double-click `index.html` and it opens in a browser. No install, no build step, no server, no external libraries, no tracking. The Arabic webfont is embedded, so it looks the same on any machine.

## What it does

| Section | What it gives you |
| --- | --- |
| CVSS calculator | Scores a vulnerability on the CVSS v3.1 base metrics, with the vector string ready to copy |
| Vulnerability playbook | 25 vulnerability classes: what it is, how to detect it, how to fix it in order, a code example, MITRE ATT&CK techniques, compliance references, and a plain-language explanation |
| CVE lookup | Pulls the score and description from NVD, adds EPSS and CISA KEV, and combines them into one verdict |
| Describe it in your own words | Type what you saw in Arabic and the tool suggests the vulnerability class and CVSS vector, with a reason for each metric |
| Findings and report | Collects multiple findings into one report: executive summary, severity distribution chart, per-finding detail, and a prioritised remediation plan |
| Attack chain | Links findings into an attack path, scores the chain as a whole, and draws it |

Severity combines CVSS (impact), EPSS (probability of exploitation in the next 30 days) and CISA KEV (known exploitation in the wild) into a single recommendation rather than three numbers that disagree. The CISA KEV catalogue is embedded, so the KEV check works offline; it refreshes itself when a connection is available.

## Offline use

Everything works offline except three optional lookups: the NVD CVE search, the EPSS fetch, and the KEV catalogue refresh. Each of those fails with a clear message and the rest of the tool keeps working. Nothing is sent anywhere else.

Saved data (findings, report settings, the attack chain, lookup caches) stays in the browser's local storage on your own machine.

## Limitations

- CVSS v3.1 only. If a CVE is scored in NVD under v2 only, the calculator says so instead of guessing.
- The plain-language classifier is rule-based and offline. When a description is ambiguous it says it is unsure and shows the closest two candidates rather than inventing one.
- Compliance mappings (ISO 27001:2022 Annex A, PCI DSS v4.0, Egyptian Data Protection Law 151/2020) are pointers to the nearest control, not a legal opinion.
- The tool does not replace manual code review.

## Editing the content

The editable content — the tool name, the interface text and all 25 playbook entries — lives in `content.json`. `index.html` loads it on start and falls back to the values embedded in the file when it is missing or there is no connection, so the tool still works offline and from `file://`.

Edit it from `admin.html`: it commits `content.json` through the GitHub API with a fine-grained token that stays in your own browser. Setup, token steps and how to revoke it: [SETUP-ADMIN.md](SETUP-ADMIN.md).

## Licence

MIT. See [LICENSE](LICENSE).
