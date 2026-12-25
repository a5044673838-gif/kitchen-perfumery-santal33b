#!/usr/bin/env python3
"""Write an inspired-by Santal 33 DIY fragrance formula to /output/entry.txt."""
import os

TEXT = """Inspired by Santal 33 (not the original): creamy sandalwood, dry cedar, soft leather.
Concentrate 10.00 g (0.01 g scale).
TOP: cardamom oil 0.35 g; violet leaf absolute (10% in DPG) 0.15 g
HEART: orris butter (10% in DPG) 0.30 g; cypriol oil 0.25 g
BASE: Iso E Super 2.60 g; Javanol 1.55 g; Polysantol 0.80 g; cedarwood Virginia 1.45 g; amyris 0.90 g; Ambrox Super 0.90 g; Helvetolide 0.55 g; isobutyl quinoline (1% in DPG) 0.20 g
Dilute to 18% EdP: 1.80 g concentrate + 8.20 g perfumer's alcohol (SDA 40B).
Method: warm Iso E Super/Ambrox/musk to 35C; add base, heart, top; stir 2 min. Rest sealed 48 h, add alcohol, shake, macerate dark/cool 3-4 weeks, shaking weekly. Chill overnight, filter if cloudy, bottle/label/date in amber glass.
Safety: never wear concentrate undiluted. Patch-test spray inside elbow; wait 24-48 h, stop if red/itchy. Keep off broken skin/eyes, away from flame/children. Check supplier IFRA sheets before scaling; violet leaf/quinoline stay pre-diluted traces.
"""

assert 1 <= len(TEXT) <= 1000, len(TEXT)

try:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
except OSError:
    path = "./entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)

print(f"wrote {path}: {len(TEXT)} characters")
