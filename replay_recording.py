#!/usr/bin/env python3
"""Launcher kept so `python3 replay_recording.py` still works. The code lives in agv/recording/replay.py."""
import runpy

if __name__ == '__main__':
    runpy.run_module('agv.recording.replay', run_name='__main__', alter_sys=True)
