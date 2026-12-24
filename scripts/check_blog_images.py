"""Check the final blog crops against a private visual review before staging or release."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def image_names(mdx: str) -> set[str]:
    # Accept both JS and JSON metadata, and only the documented static MDX paths.
    cover = r"""\bcoverImage["']?\s*:\s*"""
    covers = re.findall(cover + r"""["']posts/([\w.-]+)["']\s*[,}]""", mdx)
    if len(covers) != 1 or len(re.findall(cover, mdx)) != 1:
        raise ValueError("Expected one static posts/ coverImage")

    tags = re.findall(r"<Image\b([^>]*)>", mdx)
    if not tags or re.search(r"<img\b|!\[", mdx):
        raise ValueError("Use inline <Image> tags for every blog image")
    names = set(covers)
    for tag in tags:
        src = re.search(r"""\ssrc\s*=\s*\{\s*getImageUrl\s*\(\s*["']posts/([\w.-]+)["']\s*\)\s*\}""", tag)
        if not src or len(re.findall(r"\ssrc(?:Set)?\s*=", tag, re.IGNORECASE)) != 1:
            raise ValueError("Each Image needs a static src={getImageUrl('posts/...')}")
        names.add(src.group(1))
    return names


def check_text(name: str, text: str) -> None:
    text = unicodedata.normalize("NFKC", text)
    # A single stray letter is common OCR noise on shelves and textured backgrounds.
    if sum(c.isalpha() and "LATIN" not in unicodedata.name(c, "") for c in text) >= 2:
        raise ValueError(f"{name}: non-Latin text detected. Choose a local or neutral image.")
    if any(unicodedata.category(c) == "Sc" and c != "€" for c in text):
        raise ValueError(f"{name}: non-euro currency detected. Choose a local or neutral image.")


def scan_images(paths: list[Path]) -> None:
    try:
        result = subprocess.run(
            ["swift", str(ROOT / "scripts/blog_image_text.swift"), *map(str, paths)],
            capture_output=True, text=True, timeout=120, check=True,
        )
    except (OSError, subprocess.SubprocessError) as error:
        raise ValueError(f"Image OCR failed. Check macOS Vision, Swift and image files. {getattr(error, 'stderr', '')}") from error
    results = json.loads(result.stdout)
    if not isinstance(results, list) or len(results) != len(paths) or not all(isinstance(s, str) for s in results):
        raise ValueError("Image OCR did not return one text result per file")
    for path, text in zip(paths, results):
        check_text(path.name, text)


def validate_review(path: Path) -> str:
    review = json.loads(path.read_text())
    article = (path.parent / review.get("article", "reviewed.mdx")).read_bytes()
    names = image_names(article.decode())
    assets = review["assets"]
    if len(assets) != len(names) or {a["file"] for a in assets} != names:
        raise ValueError(f"{path}: review every cover and inline image in the final MDX exactly once")
    directory = path.parent / review.get("imagesDir", "assets")
    paths = []
    for asset in assets:
        image = directory / asset["file"]
        if hashlib.sha256(image.read_bytes()).hexdigest() != asset.get("sha256"):
            raise ValueError(f"{image}: missing or stale image hash. Inspect the final crop again.")
        note = asset.get("localeEvidence")
        if asset.get("localeFit") not in ("local", "neutral") or not isinstance(note, str) or not note.strip():
            raise ValueError(f"{image}: inspect the final crop and record localeFit and localeEvidence")
        paths.append(image)
    scan_images(paths)
    return hashlib.sha256(article).hexdigest()


def check_releases(profile: dict, new_records: list[dict], reviews: list[Path]) -> None:
    if "blogImagePolicy" not in profile:
        if reviews:
            raise ValueError("Set blogImagePolicy on the selected profile before supplying --image-review")
        return
    if profile["blogImagePolicy"] != "latin-euro":
        raise ValueError("Unsupported blogImagePolicy")
    if len(reviews) != len(new_records):
        raise ValueError("Pass one --image-review image-inventory.json per new release record")
    if sorted(validate_review(path) for path in reviews) != sorted(r["hash"] for r in new_records):
        raise ValueError("Image reviews must match the exact MDX hashes being released")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventory", type=Path)
    args = parser.parse_args()
    print("Latin/euro image check passed for MDX", validate_review(args.inventory))
