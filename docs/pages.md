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

There is one canonical source repository. The organization [certashift](https://github.com/certashift) owns a small [public Apache-2.0 Pages publisher](https://github.com/certashift/certashift.github.io); it does not duplicate website source or move the issue board. The free branded address is https://certashift.github.io/ (initial full deployment tracked in [#29](https://github.com/AmirHosseinAlikhahMishamandani/certashift/issues/29) and [publisher PR #2](https://github.com/certashift/certashift.github.io/pull/2)).

```mermaid
flowchart LR
  A[Canonical issue + PR] --> B[Canonical CI + reviewed main]
  B --> C[Original Pages fallback]
  B --> D[Organization publisher reads main]
  D --> E[Verify site, fixtures, JavaScript]
  E --> F[Artifact + source.json]
  F --> G[Main-only Pages environment]
  G --> H[certashift.github.io]
```

The publisher runs on its main pushes, daily, or manual dispatch on its main. Its PRs require a linked open issue and validate without deploying. The artifact only includes public website files, LICENSE, NOTICE and source.json; the manifest records source and publisher commit IDs plus the workflow run ID. Each deployment validates the exact source checkout. A failure leaves the previous successful deployment in place. The public standard runner and Pages are used without paid services. Daily refresh is scheduled, not a guaranteed publication SLA.

### Original site / fallback

1. Make changes on a feature branch and open a PR to `main`; the required CI gate includes a website-check job.
2. Merge the approved or owner-exception PR after all mandatory rules pass. Never push directly to main.
3. The Pages workflow runs on main push, validates the site and uploads a Pages artifact. Its deployment job runs only on main with scoped Pages and OIDC permissions. No PR deploys. Do not grant PR workflows write access.
4. Verify the Pages deployment run, public site, all navigation and deployed commit; close issue #24 when verified.

Original site address: https://amirhosseinalikhahmishamandani.github.io/certashift/ (desktop site and main deployment confirmed on 2026-12-24; mobile verification remains outstanding).

Repository Pages settings: https://github.com/AmirHosseinAlikhahMishamandani/certashift/settings/pages

The original publishing source is configured and its first reviewed merge and successful deployment are complete. The `github-pages` environment should allow deployments only from the default branch. The workflow separately checks `refs/heads/main`. If publishing fails, inspect logs and fix with another PR. To revert a site change, submit a revert PR; do not rewrite main history.

### Branded deployment verification

After the publisher PR is merged, verify the [publisher Actions run](https://github.com/certashift/certashift.github.io/actions), root URL, HTTPS, all four pages, keyboard/mobile behavior, and [source.json](https://certashift.github.io/source.json) against the recorded canonical commit. Verify the repository homepage points to the full branded site; do not set it before the branded deployment is confirmed. Keep [publisher issue #1](https://github.com/certashift/certashift.github.io/issues/1), [parent issue #29](https://github.com/AmirHosseinAlikhahMishamandani/certashift/issues/29) and the relevant #24 verification work open until acceptance criteria are met. If publication is delayed, retain the functioning original Pages address. Do not edit the deployed artifact or push to main; fix source via PR and dispatch the publisher.

## Custom domain (optional)

The name spelling is **CertaShift**. The free branded GitHub Pages address uses this spelling. Confirm the exact preferred custom domain and control of it before configuring. No registration, purchase, DNS change or custom-domain binding was made. Verify domain ownership in the GitHub profile before mapping the DNS and adding the repository custom domain. Enforce HTTPS after GitHub validates DNS. Do not claim domain ownership or name clearance.

- [GitHub Pages publishing configuration](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)
- [Verify a custom domain](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/verifying-your-custom-domain-for-github-pages)
