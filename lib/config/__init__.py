# ------------------------------------------------------------------------------
# Modified from HRNet-Human-Pose-Estimation 
# (https://github.com/HRNet/HRNet-Human-Pose-Estimation)
# Copyright (c) Microsoft
# ------------------------------------------------------------------------------

from .default import _C as cfg
from .default import update_config
from .models import MODEL_EXTRAS

import os.path as osp
import sys


# def add_path(path):
#     if path not in sys.path:
#         sys.path.insert(0, path)
#
#
# this_dir = osp.dirname(__file__)
#
# lib_path = osp.join(this_dir, '..', 'lib')
# add_path(lib_path)

# import sys
# sys.path.insert(0, '/absolute/../lib')
# def add_path(path):
#     if path not in sys.path:
#         sys.path.insert(0, path)
#
#
# this_dir = osp.dirname(__file__)
#
# lib_path = osp.join(this_dir, '..', 'lib')
# add_path(lib_path)
#
# mm_path = osp.join(this_dir, '..', 'lib/poseeval/py-motmetrics')
# add_path(mm_path)