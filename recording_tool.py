#!/usr/bin/env python3
"""Launcher kept so `python3 recording_tool.py` still works. The code lives in agv/recording/tool.py."""
import runpy

if __name__ == '__main__':
    runpy.run_module('agv.recording.tool', run_name='__main__', alter_sys=True)
