#!/usr/bin/env python3
"""Launcher kept so `python3 agv_cam_only.py` still works. The code lives in agv/cam_only.py."""
import runpy

if __name__ == '__main__':
    runpy.run_module('agv.cam_only', run_name='__main__', alter_sys=True)
