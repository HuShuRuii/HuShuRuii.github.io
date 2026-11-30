# Shurui's personal homepage

A responsive personal homepage and Markdown blog, ready for GitHub Pages.

## Preview locally

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python build.py
.venv/bin/python -m http.server 8765 --directory dist
```

Open http://localhost:8765.

## Add a blog post

Create a file in `posts/`, such as `2026-12-01-my-first-post.md`:

```markdown
Title: My first post
Date: 2026-12-01
Category: Personal
Summary: A sentence about this post.

Write your post here using Markdown.
```

Set `Draft: true` in the metadata to exclude a post. Sample posts are clearly labeled and can be replaced. Update `site.json` for your name, introduction and GitHub link. The template and stylesheet are in `build.py` and `assets/style.css`.

## Publish on GitHub Pages

Repository: https://github.com/HuShuRuii/HuShuRuii.github.io

Website: https://hushuruii.github.io/

Pages publishes the generated `gh-pages` branch. After editing posts:

```sh
.venv/bin/python publish.py
git add posts site.json assets build.py publish.py README.md
git commit -m "Update homepage and blog"
git push origin main
```

`publish.py` builds all non-draft Markdown posts and updates the `gh-pages` branch without force pushing. It requires a working GitHub login and a Git author identity. The source stays on `main`.

The `.openai` directory is excluded from GitHub: it belongs to an earlier, unpublished Sites registration and is not needed for GitHub Pages. A GitHub Actions workflow is available locally in `pages-workflow.example.yml`; using it would require workflow write permissions and switching Pages to GitHub Actions.
