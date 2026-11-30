# Policy Impact Desk
Monitor → Filter & Score → Impact Assessment → Policy Brief (EN/AR). Static site + GitHub Actions.
## Deploy
1. Push to GitHub. 2. Settings → Pages → Deploy from branch `main` / root.
3. Settings → Actions → General → Workflow permissions → Read and write. 4. Actions → "Update news" → Run workflow.
## Customize
- Organizations: `data/sources.json` (`q` = search query, e.g. `site:cbj.gov.jo`).
- Portfolio weights, KPIs, keywords: top of `index.html` script.
- Grammar check uses the public LanguageTool API (text is sent to api.languagetool.org).
Illustrative tool, not investment advice. Verify portfolio weights against official SSIF reports.
