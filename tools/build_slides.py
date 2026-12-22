"""Chụp từng slide trong slides.html bằng Chrome/Edge headless rồi ghép thành docs/slides.pdf.

Cần: Chrome hoặc Edge, và `pip install pillow pymupdf`. Chạy: python tools/build_slides.py
"""
import io
import re
import shutil
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pymupdf
from PIL import Image

HERE = Path(__file__).resolve().parent
HTML = HERE / "slides.html"
OUT = HERE.parent / "docs" / "slides.pdf"
W, H, SCALE = 1920, 1080, 2
# PDF không phát được video trong Chrome/Edge, nên khung video ở slide 10 là link tới file trên GitHub.
VIDEO_URL = ("https://github.com/ngth1010v/P10-matrix-led-clock/blob/main/docs/images/"
             "1797906432693_119509670933640358_9029989784483999838.mp4")
VIDEO_BOX = (292, 170, 1628, 922)  # px trên slide 1920 x 1080

BROWSER = next((b for b in (
    shutil.which("chrome"), shutil.which("google-chrome"), shutil.which("chromium"), shutil.which("msedge"),
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
) if b and Path(b).exists()), None)
if not BROWSER:
    raise SystemExit("Không tìm thấy Chrome hoặc Edge")

ids = re.findall(r'<section id="(s\d+)"', HTML.read_text(encoding="utf-8"))


def capture(sid, tmp):
    png = Path(tmp) / f"{sid}.png"
    # Cửa sổ cao hơn slide vì headless có thể trừ phần khung trình duyệt; phần thừa được cắt bỏ.
    subprocess.run([BROWSER, "--headless=new", "--hide-scrollbars", f"--user-data-dir={tmp}/{sid}",
                    f"--window-size={W},{H + 200}", f"--force-device-scale-factor={SCALE}",
                    "--virtual-time-budget=3000", f"--screenshot={png}", f"{HTML.as_uri()}#{sid}"],
                   check=True, capture_output=True, timeout=60)
    with Image.open(png) as im:
        assert im.width == W * SCALE and im.height >= H * SCALE, f"{sid}: ảnh sai cỡ {im.size}"
        return im.convert("RGB").crop((0, 0, W * SCALE, H * SCALE))


with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp, ThreadPoolExecutor(4) as pool:
    pages = list(pool.map(lambda sid: capture(sid, tmp), ids))

# 288 dpi: trang 13.33 x 7.5 inch, đúng khổ slide 16:9
buf = io.BytesIO()
pages[0].save(buf, "PDF", save_all=True, append_images=pages[1:], resolution=288, quality=92, title="Đồng hồ LED P10 dùng ESP32")
with pymupdf.open(stream=buf.getvalue(), filetype="pdf") as doc:
    page = doc[ids.index("s10")]
    k = page.rect.width / W
    page.insert_link({"kind": pymupdf.LINK_URI, "from": pymupdf.Rect(*(v * k for v in VIDEO_BOX)), "uri": VIDEO_URL})
    doc.save(OUT)
print(f"{OUT}: {len(pages)} trang, {OUT.stat().st_size / 1e6:.1f} MB")
