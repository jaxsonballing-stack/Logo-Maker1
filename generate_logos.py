#!/usr/bin/env python3
"""
WorkoutsRUs Logo Generator
Uses Recraft AI API to generate 20 logo variations.
Run: python3 generate_logos.py
"""

import os
import json
import time
import urllib.request
import urllib.error
from pathlib import Path

API_KEY = "lHc93sSRWUn9Ic79LzQW7A4aAyiTo1CcPGc1u3iufzqthsGhtCxAzcdjx8nQM4Up"
API_URL = "https://external.api.recraft.ai/v1/images/generations"
OUT_DIR = Path("workoutsrus-logos")

PROMPTS = [
    # Shield / Badge Emblems
    "Bold sports shield emblem logo for 'WorkoutsRUs', blue purple pink gradient, dumbbell icon centered, strong serif lettering, thick border, gym fitness brand, white background",
    "Hexagon badge logo 'WorkoutsRUs', neon blue and hot pink color scheme, lightning bolt inside, modern athletic font, dark inner background, glowing edges",
    "Circular emblem logo 'WorkoutsRUs', purple to pink gradient ring, muscular arm silhouette in center, bold white text around ring, professional sports style",
    "Diamond shield crest 'WorkoutsRUs', royal blue and violet with pink accent, crossed dumbbells motif, premium gym brand, white background",
    "Vintage sports badge 'WorkoutsRUs', retro gym label style, blue purple pink three-tone, barbell graphic, bold condensed lettering",
    # Icon + Text Lockups
    "Stacked monogram 'WR' logo, geometric angular letterforms, blue purple pink gradient fill, fitness brand, circular frame",
    "'WorkoutsRUs' logo with flexing arm icon, flat vector design, blue purple pink palette, bold chunky font, white background",
    "Sport wordmark logo 'WORKOUTS R US', gradient fill blue to magenta, italic condensed athletic font, motion speed lines, clean white background",
    "Futuristic 'WRU' monogram, chrome blue and neon pink, angular sci-fi letterforms, gym tech aesthetic, glowing outline",
    "Minimalist bold logo 'WorkoutsRUs', blue to pink gradient text, small dumbbell icon above text, clean sans-serif font, white background",
    # Mascot / Character
    "Cartoon mascot buff strongman lifting barbell, logo for 'WorkoutsRUs', blue and purple outfit, pink highlights, circle frame, gym logo style",
    "Fierce eagle mascot gym logo 'WorkoutsRUs', wings spread holding dumbbell, blue purple pink feathers, athletic badge frame",
    "Fire and lightning gym mascot logo 'WorkoutsRUs', abstract figure mid-lift, blue and pink energy aura, bold font, dark background",
    "Animated muscle bear mascot logo for 'WorkoutsRUs', blue purple pink outfit, lifting weights, bold text below, cartoon style",
    # Abstract / Geometric
    "Abstract geometric logo 'WorkoutsRUs', interlocking W and R shapes, blue to purple to pink gradient, modern fitness brand, minimal clean",
    "Gradient lightning bolt logo mark for 'WorkoutsRUs', blue purple pink color flow, bold text below, white background",
    "Angular mountain peak logo 'WorkoutsRUs', represents peak performance, blue to pink gradient, bold sans-serif text, white background",
    # Premium / Luxury
    "Luxury premium gym logo 'WorkoutsRUs', dark navy background, gold and pink accents, ornate shield with dumbbell, elegant serif font, crest style",
    "Sleek high-end fitness logo 'WorkoutsRUs', deep purple background, gradient blue-to-pink lettering, minimalist barbell icon, modern luxury aesthetic",
    "Neon gradient gym logo 'WorkoutsRUs', synthwave aesthetic, electric blue and pink glow, dark background, bold futuristic font, dumbbell silhouette",
]


def generate(prompt: str, index: int) -> bool:
    filename = OUT_DIR / f"logo-{index:02d}.png"
    body = json.dumps({
        "prompt": prompt,
        "style": "vector_illustration",
        "size": "1024x1024",
    }).encode()

    req = urllib.request.Request(
        API_URL,
        data=body,
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
        },
    )

    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = json.load(resp)

        image_url = data["data"][0]["url"]

        # Download the image
        with urllib.request.urlopen(image_url, timeout=60) as img_resp:
            with open(filename, "wb") as f:
                f.write(img_resp.read())

        print(f"  [✓] logo-{index:02d}.png saved")
        return True

    except urllib.error.HTTPError as e:
        body = e.read().decode()
        print(f"  [✗] logo-{index:02d}: HTTP {e.code} — {body[:200]}")
        return False
    except Exception as e:
        print(f"  [✗] logo-{index:02d}: {e}")
        return False


def main():
    OUT_DIR.mkdir(exist_ok=True)
    print(f"Generating {len(PROMPTS)} logos into ./{OUT_DIR}/\n")

    success = 0
    for i, prompt in enumerate(PROMPTS, 1):
        print(f"[{i:02d}/{len(PROMPTS)}] {prompt[:60]}...")
        if generate(prompt, i):
            success += 1
        if i < len(PROMPTS):
            time.sleep(0.5)  # small delay between requests

    print(f"\nDone! {success}/{len(PROMPTS)} logos saved to ./{OUT_DIR}/")
    print("Share the ones you like and I'll refine + finalize them.")


if __name__ == "__main__":
    main()
