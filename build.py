"""Build the Cosmos / Hexo website (compatibility entrypoint)."""
from pathlib import Path
import subprocess

if __name__ == '__main__':
    subprocess.run(['npm', 'run', 'build'], cwd=Path(__file__).resolve().parent, check=True)
