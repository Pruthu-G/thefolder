import sys
import subprocess
import os 
from pathlib import Path

gsplat_cwd = Path("/home/pruthu/thefolder/splat")
hloc_cwd = Path("/home/pruthu/thefolder/grape_cmu")

hloc_git = subprocess.run(
    ["git","clone","https://github.com/cvg/Hierarchical-Localization.git"],
    cwd = str(gsplat_cwd)
)

gsplat_git = subprocess.run(
    ["git","clone","https://github.com/nerfstudio-project/gsplat.git"],
    cwd = str(gsplat_cwd)
)
