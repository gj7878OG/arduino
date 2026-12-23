#!/usr/bin/env python3
"""Launcher kept so `python3 agv_drive_arduino.py` still works. The code lives in agv/drive.py."""
import runpy

if __name__ == '__main__':
    runpy.run_module('agv.drive', run_name='__main__', alter_sys=True)
