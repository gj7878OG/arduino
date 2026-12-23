#!/usr/bin/env python3
"""Launcher kept so `python3 agv_motortest.py` still works. The code lives in agv/motortest.py."""
import runpy

if __name__ == '__main__':
    runpy.run_module('agv.motortest', run_name='__main__', alter_sys=True)
