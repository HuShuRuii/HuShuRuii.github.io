# shuruihu's homepage & blog

Website: https://hushuruii.github.io/

Built with [Cosmos](https://github.com/cweiai/hexo-theme-cosmos) 1.0.6 and Hexo 8.1.2. The theme is installed from the upstream distribution archive in `vendor/`; its original license and bundled third-party notices are retained. Personal overrides are separate from the theme.

## Set up and preview

Requires Node.js 20+ and Python 3 for the publishing helper.

```sh
npm ci
npm run build
npm run dev
```

Open http://127.0.0.1:8765. Python is not needed for previewing or building.

## Edit your profile

- `source/_content/about.html`: education, internship and research experience, skills.
- `_config.cosmos.yml`: cover text, navigation, sidebar profile, theme preferences.
- `_config.yml`: author, site URL and Hexo settings.
- `source/css/personal.css`: small site-specific style additions.

The experience summaries follow the supplied CV. Squarepoint is explicitly marked as incoming Summer 2027. The original CV file, telephone number, and email are not included in the public repository.

## Add a blog post

```sh
npm run new -- "My first post"
```

Edit the generated Markdown file in `source/_posts/`:

```markdown
---
title: My first post
date: 2026-12-01 12:00:00
description: A sentence about this post.
categories: [Personal]
tags: [Notes]
---

Write your post here using Markdown.
```

The blog starts empty. Local search is disabled until there are posts; enable `search.enabled` in `_config.cosmos.yml` when you need it. Create unpublished drafts in `source/_drafts/`, rather than `source/_posts/`. Future posts are excluded until their publication date.

## Publish

With a working GitHub CLI login (`gh auth login`):

```sh
npm run build
git add _config.yml _config.cosmos.yml source package.json package-lock.json build.py publish.py README.md vendor tools .gitignore .gitattributes
git commit -m "Update profile and blog"
git push origin main
python3 publish.py
```

`publish.py` rebuilds and pushes the generated output to `gh-pages` without force pushing. GitHub Pages publishes that branch. Source stays on `main`; generated files and dependencies are not tracked there.

The ignored `.openai` directory is unrelated to GitHub Pages. The original Python template was replaced by Hexo. `pages-workflow.example.yml` is an optional workflow example; it is not an active workflow.

## Market Thoughts and brand marks

`/markets/` is a dedicated Market Thoughts page. Its content is in `source/_content/markets.html`; it starts empty. The About page uses locally stored SVG marks from the official [HKUST website](https://hkust.edu.hk/) and [Squarepoint website](https://www.squarepoint-capital.com/). Junson uses the logo shown in its Altss profile; Youmeili uses the artwork linked as its official website icon; Zhenhai uses the school-published logotype. No logo color filters are applied.


Logo source record:
- HKUST: https://hkust.edu.hk/sites/default/files/2024-03/HKUST_logo_1.svg
- Squarepoint: embedded SVG on https://www.squarepoint-capital.com/
- Zhenhai: school-published culture page https://www.huijiaoyun.com/index.php?id=356996&r=space/school/content/view&sid= (linked original red/orange logotype)
- Youmeili: https://ym-fund.com/ (official linked PNG icon)
- Junson: https://altss.com/profile/junson-capital-cai-kui-family-office (navy/gray logo)

The book shelf lists the supplied second edition of *Fixed Income Relative Value Analysis*, by Doug Huggins and Christian Schaller, with a small cover thumbnail and publisher link. The PDF itself is not included.


The visual treatment takes cues from the palette, light, and quiet composition of Andrei Tarkovsky's *Mirror* (1975). It uses CSS surfaces and typography; no film stills are shipped. Logos retain their supplied color artwork.
