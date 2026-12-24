# Website and Pages deployment

CertaShift has a static, dependency-free public engineering showcase. It is a project website, not a hosted verifier. GitHub Pages (GitHub Actions publishing source) serves the contents of `website/` with responsive HTML/CSS, an accessible illustrative fixture chart, and a tiny JavaScript scenario selector. No trackers, accounts, backend, real data, external JS or package downloads are required by the website.

## Preview and validate

From the repository root:

```sh
python3 scripts/check_fixtures.py
python3 scripts/check_site.py
node --test scripts/test_site_demo.cjs
python3 -m http.server 8000 --directory website
```

Open http://localhost:8000/ (for preview only). Check the overview, platform, engineering and documentation pages on desktop and mobile; check the three scenario choices with keyboard and pointer. The static validation ensures relative URL compatibility and local/docs links. JS scenario outputs mirror the known fixture; they are not live proof or computed benchmark results. The proposed benchmark corpus chart is explicitly a design target.

## Publish

1. Make changes on a feature branch and open a PR to `main`; the required CI gate includes a website-check job.
2. Merge the approved or owner-exception PR after all mandatory rules pass. Never push directly to main.
3. The Pages workflow runs on main push, validates the site and uploads a Pages artifact. Its deployment job runs only on main with scoped Pages and OIDC permissions. No PR deploys. Do not grant PR workflows write access.
4. Verify the Pages deployment run, public site, all navigation and deployed commit; close issue #24 when verified.

Expected default site address after successful deployment: https://amirhosseinalikhahmishamandani.github.io/certashift/

Repository Pages settings: https://github.com/AmirHosseinAlikhahMishamandani/certashift/settings/pages

The publishing source is configured; the actual site is not live until the first reviewed merge and successful deployment. The `github-pages` environment should allow deployments only from the default branch. The workflow separately checks `refs/heads/main`. If publishing fails, inspect logs and fix with another PR. To revert a site change, submit a revert PR; do not rewrite main history.

## Custom domain (optional)

The name spelling is **CertaShift**. The requested `cerashift.io` omits the 't'; confirm the exact preferred domain and control of it before configuring. Use the default GitHub Pages address now. No registration, purchase, DNS change or custom-domain binding was made. Verify domain ownership in the GitHub profile before mapping the DNS and adding the repository custom domain. Enforce HTTPS after GitHub validates DNS. Do not claim domain ownership or name clearance.

- [GitHub Pages publishing configuration](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)
- [Verify a custom domain](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/verifying-your-custom-domain-for-github-pages)
