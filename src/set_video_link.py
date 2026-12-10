"""Replace the demo-video placeholder in BOTH PPT copies with a real, clickable link.

Updates:
  1) Autoinvoice/report/AutoInvoice项目报告.pptx  (project copy)
  2) Desktop/maeg5710wjw.pptx                     (submission copy)

Run: double-click set_video_link.bat, paste the YouTube URL, press Enter.
Safe to run more than once.
"""
import sys
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor

ROOT = Path(__file__).resolve().parent.parent
DESKTOP = Path.home() / "Desktop"
PPT_PATHS = [
    ROOT / "report" / "AutoInvoice项目报告.pptx",
    DESKTOP / "maeg5710wjw.pptx",
]
PLACEHOLDER = "REPLACE_WITH_YOUR_VIDEO_ID"
PLACEHOLDER_NOTE = "PLACEHOLDER — upload your recording, then paste the real URL"


def video_id(url):
    u = url.strip()
    if "youtu.be/" in u:
        return u.split("youtu.be/")[-1].split("?")[0]
    if "v=" in u:
        return u.split("v=")[-1].split("&")[0]
    return u


def patch(path, url, vid):
    if not path.exists():
        print("  [SKIP] not found: %s" % path)
        return
    lock = path.parent / ("~$" + path.name)
    if lock.exists():
        print("  [NOTE] %s seems open in PowerPoint; close it first if saving fails." % path.name)
    try:
        prs = Presentation(str(path))
    except Exception as exc:
        print("  [FAIL] cannot open %s: %s" % (path.name, exc))
        return

    last = prs.slides[-1]
    changed = 0
    for shape in last.shapes:
        if not shape.has_text_frame:
            continue
        for para in shape.text_frame.paragraphs:
            for run in para.runs:
                text = run.text
                if PLACEHOLDER in text:
                    run.text = text.replace(PLACEHOLDER, vid)
                    run.hyperlink.address = url
                    run.font.color.rgb = RGBColor(0x05, 0x63, 0xC6)
                    run.font.underline = True
                    changed += 1
                elif PLACEHOLDER_NOTE in text:
                    run.text = "Click the link above to watch the 3-minute demo"

    try:
        prs.save(str(path))
        print("  [OK] %s: %d link(s) updated and clickable" % (path.name, changed))
    except Exception as exc:
        print("  [FAIL] cannot save %s: %s" % (path.name, exc))
        print("         Close PowerPoint and run this again.")


def main():
    if len(sys.argv) < 2 or not sys.argv[1].strip():
        print("Paste your YouTube link and press Enter. Example:")
        print("  https://www.youtube.com/watch?v=abc123XYZ")
        return
    url = sys.argv[1].strip()
    if "youtube.com/watch" not in url and "youtu.be/" not in url:
        print("[WARN] This does not look like a YouTube link, but will be written anyway.")
    vid = video_id(url)
    print("Updating both PPT copies ...")
    for p in PPT_PATHS:
        patch(p, url, vid)


if __name__ == "__main__":
    main()
