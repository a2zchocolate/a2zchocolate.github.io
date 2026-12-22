"""Rebuild zh-hant/ from zh-hans/ (OpenCC, Taiwan wording). Run after editing any zh-hans page.
Needs: pip install opencc-python-reimplemented"""
import pathlib, shutil
from opencc import OpenCC
root = pathlib.Path(__file__).parent
src, dst = root/"zh-hans", root/"zh-hant"
cc = OpenCC("s2twp")
# Same wording choices as songsoul.fyi: (converted text, what it should say)
FIX = [("臺", "台"), ("自制", "自製"), ("郵箱", "信箱"),
       ("型別", "類型"), ("揹包", "背包"), ("點選", "點擊"), ("抑鬱", "憂鬱"), ("“", "「"), ("”", "」"),
       ("/zh-hans/", "/zh-hant/")]
if dst.exists(): shutil.rmtree(dst)
for f in sorted(src.rglob("*.md")):
    text = cc.convert(f.read_text(encoding="utf-8"))
    for a, b in FIX: text = text.replace(a, b)
    # Open Songsoul in Traditional Chinese as well.
    text = text.replace("](https://songsoul.fyi/gift/)", "](https://songsoul.fyi/gift/?zh=hant)")
    for p in ("", "qizhen/", "zhangxuan/"):
        text = text.replace(f"](https://songsoul.fyi/{p})", f"](https://songsoul.fyi/{p}?zh=hant)")
    out = dst/f.relative_to(src); out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
print("built", len(list(dst.rglob("*.md"))), "pages")
