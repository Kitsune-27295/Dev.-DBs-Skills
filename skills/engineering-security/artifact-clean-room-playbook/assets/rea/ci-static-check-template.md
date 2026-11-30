# Static artifact check in CI (template)

A continuous-integration job that analyses a build you produced, statically, and keeps the report. It never executes the artifact. Use it for your own releases (see `references/release-exposure-audit.md`); a third party's build needs the gate first.

Rules for the job:

- Pin everything: the runner image, each action by full commit id (look the id up yourself; none is given here), and the analysis tool by exact version.
- Read-only permissions for the repository token; no secrets in the job; no network after dependency install if your runner allows it.
- Build, then analyse the build output directory or the packaged archive; never launch it.
- Keep the report as an artifact and fail the job on your own policy (for example any `exposure_checks.py` high finding), not on the tool's exit status alone.
- Treat the report as private: it may name paths and rule hits.

Outline (adapt names; this is a sketch, not a tested workflow):

```yaml
name: static-artifact-check
on: [pull_request]
permissions:
  contents: read
jobs:
  analyse:
    runs-on: ubuntu-24.04
    steps:
      - uses: actions/checkout@<full commit id>
      - name: Build
        run: <your build command that produces ./dist>
      - name: Fingerprint and exposure checks (this skill's scripts, copied into your repo or fetched at a pinned version)
        run: |
          python -I tools/artifact_fingerprint.py dist/app.asar --json > report-fingerprint.json
          python -I tools/exposure_checks.py dist --json > report-exposure.json
      - name: Optional engine analysis (pin the tool version)
        run: <pinned package runner> <static analysis command> --json > report-analysis.json
      - uses: actions/upload-artifact@<full commit id>
        with:
          name: static-report
          path: report-*.json
```

Exit statuses to decide on in a follow-up step: 0 clean, 1 findings, 2 usage error. Retain them in the job summary. Do not publish the reports on a public page.
