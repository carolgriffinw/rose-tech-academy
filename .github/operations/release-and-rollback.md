# Website release and rollback

Use this runbook for approved production changes. The production branch is `main`; the host is GitHub Pages.

## Before release

1. Record the changed URLs, owner approval, and the last known-good production commit. Identify which flows need a live check.
2. From the repository root, run `python3 .github/scripts/verify-sitemap.py`. To preview the static pages locally, run `python3 -m http.server --bind 127.0.0.1 8000` and open `http://127.0.0.1:8000/`. The preview does not reproduce GitHub Pages' custom-domain or 404 behavior.
3. Check the affected pages at desktop and mobile widths. Exercise links, keyboard navigation, and downloads that the change touches. For shared navigation, footer, or CSS changes, check more than one page.
4. Review everything that will be published, including unlinked files. Only upload approved public files; do not include private source documents or credentials.

## Release to production

1. Merge the approved change to `main`. Open **GitHub → Actions → Deploy ROSE Tech Academy to GitHub Pages**. Confirm the run references the intended commit.
2. Wait for both **Build** and **Deploy** to succeed. A pull request run validates files but does not deploy. If the push run says **Action required**, inspect the reason before retrying. An authorized maintainer can select **Run workflow** on `main` for an approved manual release; this is not a substitute for a required approval.
3. Open the affected URLs at `https://rosetechacademy.com/` in a private browser window. Check the actual change and at least one unaffected page. If URLs or indexing directives changed, open [the XML sitemap](https://rosetechacademy.com/sitemap.xml) and confirm it returns XML, not a redirect or an HTML error page.
4. Record the production result separately from the workflow result. If you cannot check the custom domain, record production reachability as **unverified**, even when Deploy succeeded.

The workflow definition is [github-pages.yml](../workflows/github-pages.yml).

## Roll back a bad release

1. Identify the faulty commit and any newer changes that must be preserved. Revert the faulty change in a new commit; do not reset or force-push `main`.
2. Run the pre-release checks, deploy the revert through GitHub Pages, and confirm that both workflow jobs succeed for the revert commit.
3. Retest the affected production URLs and document the cause, impact, and recovery. If the problem is DNS rather than website content, use the [incident runbook](incident-response.md) instead of reverting content.

## Release record

| Date and time | Owner | Change and affected URLs | Commit and workflow | Live check | Rollback reference |
| --- | --- | --- | --- | --- | --- |
| YYYY-MM-DD HH:MM TZ | Role or team | Short description | SHA and run URL | Pass, fail, or unverified | Previous release or revert SHA |
