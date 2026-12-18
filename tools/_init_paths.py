# ------------------------------------------------------------------------------
# Modified from HRNet-Human-Pose-Estimation 
# (https://github.com/HRNet/HRNet-Human-Pose-Estimation)
# Copyright (c) Microsoft
# ------------------------------------------------------------------------------

from __future__ import absolute_import
from __future__ import division
from __future__ import print_function

import sys
# //sys.path.insert(0, '/absolute/../lib')
import os.path as osp
import sys


def add_path(path):
    if path not in sys.path:
        sys.path.insert(0, path)


this_dir = osp.dirname(__file__)

# the repository root, so that "lib.*" imports resolve
add_path(osp.abspath(osp.join(this_dir, '..')))

# lib itself, so that "dataset" and "models" resolve as top-level packages
add_path(osp.abspath(osp.join(this_dir, '..', 'lib')))

