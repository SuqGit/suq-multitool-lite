"""Lite entry point: turns on LITE mode, then runs the normal app.

LITE drops the tray icon, the auto-update machinery, and the
heavy-dependency tabs (Transfer.it download, Upload, Mega) so the
build stays small and fast on very old hardware.
"""
import os

os.environ["SUQ_LITE"] = "1"

import suq_multitool  # noqa: E402

if __name__ == "__main__":
    suq_multitool.launch_app()
