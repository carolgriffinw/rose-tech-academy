# Website incident response

Use this runbook for outages, failed deployments, missing pages, and Google indexing reports. Capture the time, exact URL, observed status or error, and latest production commit before making changes. Avoid including credentials or visitor data in incident notes.

| Symptom | Priority and first check |
| --- | --- |
| Homepage or most pages unreachable | Urgent. Test the homepage and XML sitemap from another browser or network. Distinguish DNS failure, TLS failure, and HTTP errors. |
| A current page, key download, or release fails | High. Test the exact URL and inspect the latest Build and Deploy jobs. |
| Search Console reports an exclusion but the page works | Routine unless it affects many important pages. Inspect the exact URL and check whether the exclusion is intentional. |

## Domain or HTTPS failure

1. Compare results from two networks if possible. A DNS error in one environment is not proof of a public outage.
2. In **GitHub → Settings → Pages**, verify the configured custom domain and HTTPS status. Compare the registrar's records with [GitHub's custom-domain instructions](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site). Do not replace unrelated mail or verification records.
3. After a correction, verify HTTPS on the homepage, a content page, and `/sitemap.xml`. Record when the public checks passed.

## Deployment failure

1. Confirm the workflow event, branch, and commit. Open the first failed job and record the actionable error. If the run shows **Action required** with no jobs or logs, check pending approvals and repository Actions settings with the site owner.
2. Fix the file or settings issue that caused the failure. Re-run or manually dispatch the approved release only as appropriate. If a bad release already reached production, follow the [rollback steps](release-and-rollback.md).
3. Verify both the successful deployment and the public URLs before closing the incident.

## 404, sitemap fetch, or indexing report

1. For a missing current page, compare its full URL and case with the deployed filename, sitemap entry, and canonical URL. Restore its route or redirect it only to an equivalent replacement. Keep genuine 404 responses for retired URLs without replacements; do not redirect all missing URLs to the homepage.
2. In Search Console, confirm the submitted sitemap is `https://rosetechacademy.com/sitemap.xml`, not `sitemap.html`. Open the XML URL and confirm it responds successfully with a `<urlset>` document. If it returns HTML, check the exact final URL and response before resubmitting.
3. For an individual current page, use **URL Inspection → Test Live URL**. Fix fetch errors or unintended indexing directives before requesting indexing. The visitor-facing `sitemap.html` is intentionally marked `noindex` and should remain crawlable so Google can see that directive.
4. Document the outcome: public URL verified, intentionally excluded, or still pending Google recrawl. A successful live test does not guarantee indexing.
