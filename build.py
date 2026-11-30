from pathlib import Path
from html import escape
import json, shutil, re
from datetime import date
import markdown
ROOT=Path(__file__).parent
OUT=ROOT/'dist'
if OUT.exists(): shutil.rmtree(OUT)
OUT.mkdir(exist_ok=True)
shutil.copytree(ROOT/'assets',OUT/'assets',dirs_exist_ok=True)
config=json.loads((ROOT/'site.json').read_text())
e=escape

def page(title,body,prefix='./',description=None):
 return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="{e(description or config['bio'],quote=True)}"><meta name="theme-color" content="#f7f8fc"><title>{e(title)} — {e(config['name'])}</title><link rel="icon" href="{prefix}assets/favicon.svg"><link rel="stylesheet" href="{prefix}assets/style.css"></head><body><a class="skip" href="#main">Skip to content</a><div class="shell"><header><a class="brand" href="{prefix}index.html">shurui<span>.space</span></a><nav aria-label="Main navigation"><a href="{prefix}index.html#about">About</a><a href="{prefix}index.html#writing">Writing</a><a href="{e(config['github'],quote=True)}">GitHub</a></nav></header><main id="main">{body}</main><footer><span>© {date.today().year} {e(config['name'])}</span><span>A small corner of the internet.</span><a href="{e(config['github'],quote=True)}">Find me on GitHub</a></footer></div><script src="{prefix}assets/site.js"></script></body></html>'''
posts=[]
for path in (ROOT/'posts').glob('*.md'):
 md=markdown.Markdown(extensions=['meta','fenced_code','tables','toc'])
 content=md.convert(path.read_text())
 meta={k:' '.join(v) for k,v in md.Meta.items()}
 if meta.get('draft','false').lower()=='true': continue
 for field in ['title','date','summary','category']:
  if not meta.get(field): raise ValueError(f'{path}: missing {field}')
 date.fromisoformat(meta['date'])
 meta['sample_label']=' · Sample post' if meta.get('sample','false').lower()=='true' else ''
 slug=path.stem
 target=OUT/'writing'/slug
 target.mkdir(parents=True,exist_ok=True)
 body=f'''<article class="article"><a class="back" href="../../index.html#writing">Back to writing</a><div class="eyebrow">{e(meta['category'])} · {e(meta['date'])}{meta['sample_label']}</div><h1>{e(meta['title'])}</h1><p class="article-deck">{e(meta['summary'])}</p><div class="prose">{content}</div></article>'''
 (target/'index.html').write_text(page(meta['title'],body,'../../',meta['summary']))
 posts.append(dict(meta,slug=slug))
posts.sort(key=lambda p:p['date'],reverse=True)
rows=''.join(f'''<a class="post" data-category="{e(p['category'],quote=True)}" href="./writing/{p['slug']}/index.html"><time datetime="{p['date']}">{date.fromisoformat(p['date']).strftime('%d %b %Y')}</time><div><span class="post-category">{e(p['category'])}{p['sample_label']}</span><h3>{e(p['title'])}</h3><p>{e(p['summary'])}</p></div><span class="read">Read</span></a>''' for p in posts)
categories=sorted(set(p['category'] for p in posts))
filters='<button class="filter active" data-filter="All" aria-pressed="true">All notes</button>'+''.join(f'<button class="filter" data-filter="{e(c,quote=True)}" aria-pressed="false">{e(c)}</button>' for c in categories)
body=f'''<section class="hero"><div class="hero-copy"><div class="eyebrow">A PERSONAL HOMEPAGE · HONG KONG</div><h1>Hi, I’m Shurui.<br>Always <em>curious.</em></h1><p class="intro">{e(config['bio'])}</p><a class="button" href="#writing">Explore my notes</a><a class="text-link" href="#about">A little about me</a></div><div class="art" aria-hidden="true"><div class="art-grid"></div><div class="orbit orbit-one"></div><div class="orbit orbit-two"></div><div class="orb"></div><span class="art-note">ideas in progress</span><span class="art-spark">✳</span><span class="art-caption">LEARN. MAKE. REPEAT.</span></div></section><div class="topic-strip"><span>A FEW THINGS ON MY MIND</span><div>C++ & code <i>✳</i> Finance & markets <i>✳</i> Campus & community</div></div><section id="writing" class="writing"><div class="section-heading"><div><div class="eyebrow">THE NOTEBOOK</div><h2>Learning out loud.</h2></div><p>Ideas, small discoveries, and things<br>I’m still figuring out.</p></div><div class="filters" role="group" aria-label="Filter posts">{filters}</div><div class="posts">{rows or '<p>New notes will appear here.</p>'}</div><p class="sample-note">Notes on learning, building, and everything in between.</p></section><section id="about" class="about"><div class="about-mark" aria-hidden="true">胡<span>SHURUI HU</span></div><div><div class="eyebrow">BEHIND THE NOTES</div><h2>A work in progress.<br>And happy to be one.</h2><p>I’m Shurui, a student at HKUST. This is a place for what I’m learning, what I’m making, and the ideas I want to come back to.</p><p>From understanding a line of C++ to thinking about campus community, I like having a space to connect the dots.</p><a class="text-link" href="{e(config['github'],quote=True)}">See what I’m exploring on GitHub</a></div></section><section class="closing"><span class="eyebrow">MORE TO COME</span><p>A little learning.<br>A little building. <em>A little of everything.</em></p><a href="#main">Back to top</a></section>'''
(OUT/'index.html').write_text(page('Home',body))
(OUT/'.nojekyll').touch()
print(f'Built homepage and {len(posts)} posts in {OUT}')
