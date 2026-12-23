#!/usr/bin/env python3
"""Launcher kept so `python3 web.py` still works. The code lives in agv/web/app.py."""
import runpy

if __name__ == '__main__':
    runpy.run_module('agv.web.app', run_name='__main__', alter_sys=True)
