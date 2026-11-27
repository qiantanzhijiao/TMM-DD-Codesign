"""Record the exact runtime stack used for the recorded numerical results.

Run:  python record_runtime_versions.py
Out:  runtime_versions.json (shipped at the repository root)

``environment.yml`` and ``requirements.txt`` deliberately specify compatible
lower bounds so that the code also installs on newer machines.  This file
pins what was actually measured, for the CPC/CPiP technical editor and for
anyone reproducing the recorded timings.  It records versions only; it does
not modify the environment or any recorded result.
"""
from __future__ import annotations

import json
import platform
import sys
from pathlib import Path

import matplotlib
import numpy
import scipy
import torch

HERE = Path(__file__).resolve().parent
OUT = HERE / "runtime_versions.json"

data = {
    "python": sys.version.split()[0],
    "torch": torch.__version__,
    "numpy": numpy.__version__,
    "scipy": scipy.__version__,
    "matplotlib": matplotlib.__version__,
    "platform": platform.platform(),
    "processor": platform.processor() or "not reported by platform",
    "machine": platform.machine(),
    "arithmetic": "float64 / complex128, CPU only",
    "threading": {
        "torch_num_threads": torch.get_num_threads(),
        "torch_num_interop_threads": torch.get_num_interop_threads(),
    },
    "note": (
        "Exact versions of the recorded runs. environment.yml and "
        "requirements.txt give compatible lower bounds, not a lock file."
    ),
}
OUT.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n",
               encoding="utf-8")
print(f"wrote {OUT}")
print(json.dumps({k: data[k] for k in
                  ("python", "torch", "numpy", "scipy", "matplotlib")},
                 indent=2))
