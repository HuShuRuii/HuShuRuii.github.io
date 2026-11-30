"""Build and publish the blog to the gh-pages branch without workflow permissions."""
from pathlib import Path
import shutil, subprocess, sys, tempfile
ROOT=Path(__file__).resolve().parent

def run(*args, cwd=ROOT, capture=False):
 if args[0]=='git':
  args=('git','-c','credential.helper=','-c','credential.helper=!gh auth git-credential',*args[1:])
 return subprocess.run(args,cwd=cwd,check=True,text=True,stdout=subprocess.PIPE if capture else None)

run(sys.executable,str(ROOT/'build.py'))
remote=run('git','remote','get-url','origin',capture=True).stdout.strip()
exists=bool(run('git','ls-remote','--heads','origin','gh-pages',capture=True).stdout.strip())
with tempfile.TemporaryDirectory(prefix='shurui-publish-') as folder:
 target=Path(folder)
 run('git','init','-b','gh-pages',cwd=target)
 run('git','remote','add','origin',remote,cwd=target)
 if exists:
  run('git','fetch','--depth','1','origin','gh-pages',cwd=target)
  run('git','reset','--hard','FETCH_HEAD',cwd=target)
  run('git','rm','-r','--ignore-unmatch','.',cwd=target)
 shutil.copytree(ROOT/'dist',target,dirs_exist_ok=True)
 run('git','add','--all',cwd=target)
 if run('git','status','--porcelain',cwd=target,capture=True).stdout.strip():
  run('git','commit','-m','Publish personal homepage and blog',cwd=target)
  run('git','push','origin','HEAD:gh-pages',cwd=target)
 else:
  print('Site is already up to date.')
