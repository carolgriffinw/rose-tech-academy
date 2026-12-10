# Website content maintenance

Use this checklist when adding or updating content on `rosetechacademy.com`. The site maintainer prepares the change; the site owner approves publishing.

## Where to make changes

| Change | Files to review |
| --- | --- |
| Learning path or course | The relevant `path-*.html` page, `learning-paths.html`, and related articles. Check the homepage if it features the subject. |
| Blog article | The relevant `blog-*.html` page and its listing in `blog.html`. Keep the excerpt, page description, social metadata, and structured data consistent when the article's scope changes. |
| Affiliate partner | `partners.html`, `affiliate-disclosure.html`, and any affected references on the homepage, FAQ, paths, or articles. |
| Public download | Add the file under `documents/` and a descriptive link in `resources.html`. Follow the [download instructions](../../documents/README.md). |
| New, moved, or retired page | Update inbound links, `sitemap.xml`, and the visitor-facing `sitemap.html` as appropriate. Keep an existing URL if only its title or copy changes. |

## Editorial checklist

- [ ] Compare certification names, exam codes, and eligibility against the issuer's official page. Distinguish a training course or completion certificate from a professional certification.
- [ ] Open each changed course link and confirm it lands on the intended vendor and course. Preserve approved affiliate destinations, link attributes, and any tracking markup that belongs to the link.
- [ ] Attribute prices, guarantees, and offer terms to the provider. Do not imply ROSE Tech Academy issues a certification or guarantees an exam outcome.
- [ ] Check headings, descriptive link text, image alternatives where applicable, and consistent punctuation. Use periods for complete statements and preserve question marks.
- [ ] For a new indexable page, add its full HTTPS URL to `sitemap.xml`, give the page the matching canonical URL, and link it from a relevant public page. Keep the HTML site map and the 404 page out of the XML sitemap.
- [ ] Hand off the changed URLs and any special checks to the release owner. Follow the [release checklist](release-and-rollback.md).

## Monthly review

- [ ] Review Search Console for sitemap errors and unexpected exclusions on current pages. Record the exact URL and reported reason before making changes.
- [ ] Check certification updates, featured course availability, affiliate destinations, and offer wording. Prioritize resources that drive enrollment or refer to eligibility.
- [ ] Check key visitor routes on desktop and mobile: homepage, learning paths, blog, Resources, Contact, and the HTML site map.
- [ ] Confirm public downloads are intentional. Remove approved temporary downloads when no longer needed, then deploy the removal. Removing a file from the live site does not erase earlier Git history.
- [ ] Record findings in the team's existing tracker with the affected URL, priority, owner, and follow-up date. Do not record passwords or visitor data.
