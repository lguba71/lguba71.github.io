"""Generate compact social cards from published article illustrations."""
from pathlib import Path
import re
from PIL import Image, ImageOps

root = Path(__file__).resolve().parents[1]
pattern = re.compile(r'!\[[^\]\n]*\]\(\s*(/[A-Za-z0-9_/.%-]+\.webp)(?:\s+["\'][^\n]*?["\'])?\s*\)', re.I)
sources = set()
for folder in ("_posts", "hu/jegyzetek"):
    for post in (root / folder).glob("*.md"):
        match = pattern.search(post.read_text(encoding="utf-8"))
        if match:
            sources.add(match.group(1))

for url in sorted(sources):
    source = (root / url.lstrip("/")).resolve()
    if not source.is_relative_to(root) or not source.is_file():
        raise FileNotFoundError(url)
    target = root / "assets/img/social" / (source.relative_to(root).as_posix().replace("/", "__") + ".jpg")
    target.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(source) as image:
        rgba = ImageOps.exif_transpose(image).convert("RGBA")
        rgb = Image.new("RGB", rgba.size, "#F4F6F8")
        rgb.paste(rgba, mask=rgba.getchannel("A"))
        fitted = ImageOps.contain(rgb, (1200, 630), Image.Resampling.LANCZOS)
        canvas = Image.new("RGB", (1200, 630), "#F4F6F8")
        canvas.paste(fitted, ((1200-fitted.width)//2, (630-fitted.height)//2))
        canvas.save(target, "JPEG", quality=88, optimize=True, progressive=False)
    print(f"{target.relative_to(root)}: {target.stat().st_size} bytes")
