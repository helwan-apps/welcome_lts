#!/usr/bin/env python3
# CREATED BY Saeed Badrelden <saeedbadrelden2021@gmail.com>
"""Entry point of Helwan Welcome. The code lives in the helwan_welcome package."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from helwan_welcome.app import main  # noqa: E402

if __name__ == "__main__":
    main()
