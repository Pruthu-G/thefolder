import subprocess
from pathlib import Path
import os
import sys

env = os.environ.copy()
env["CUDA_VISIBLE_DEVICES"] = "0"
cc_dir = Path("/home/pruthu/thefolder/grape_cmu/output/sfm_disk_disk_lightglue/distorted")
st_dir = Path("/home/pruthu/thefolder/splat/gsplat/examples/simple_trainer.py")

cmd = [
    sys.executable, str(st_dir), "default",
    "--data_dir", str(cc_dir),
    "--data_factor","4"
]

result = subprocess.run(cmd,env=env)