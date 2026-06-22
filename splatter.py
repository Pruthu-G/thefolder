import os
import subprocess 
from pathlib import Path

gsplat_cwd = Path("/home/pruthu/thefolder/splat")
hloc_cwd = Path("/home/pruthu/thefolder/grape_cmu")

gsplat_python = gsplat_cwd / ".gsplat_venv" / "bin" / "python"
hloc_python = hloc_cwd / ".hloc_venv" / "bin" /"python"

hloc_runner = subprocess.run(
    [str(hloc_python), "code/pipeline.py"],
    cwd = hloc_cwd
)

gsplat_runner = subprocess.run(
    [str(gsplat_python), "runner.py"],
    cwd = gsplat_cwd
)

