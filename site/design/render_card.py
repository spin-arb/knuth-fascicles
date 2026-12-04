#!/usr/bin/env python3
"""Render site/design/social-card.html to site/assets/social.png (1200x630) with Playwright.

    uv run --no-project -p 3.13 --with playwright==1.56.0 python site/design/render_card.py
"""
import os
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
with sync_playwright() as pw:
    exe = os.environ.get("KF_CHROMIUM")
    b = pw.chromium.launch(executable_path=exe) if exe else pw.chromium.launch()
    pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto((HERE / "social-card.html").as_uri(), wait_until="networkidle")
    pg.screenshot(path=str(HERE.parent / "assets/social.png"))
    b.close()
