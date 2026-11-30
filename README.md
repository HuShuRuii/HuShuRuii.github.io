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

Push this folder to a new repository (for a root homepage, name it `HuShuRuii.github.io`). In the repository's **Settings → Pages**, select **GitHub Actions** as the build source. The included workflow builds and publishes the site on pushes to `main`, or can be started manually. Relative asset URLs also support a project repository.

The .openai directory is excluded from GitHub: it belongs to an earlier, unpublished Sites registration and is not needed for GitHub Pages.
