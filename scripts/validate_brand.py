#!/usr/bin/env python3
"""Validate LYRA-Brand-System brand.json and products.json schemas and SVG assets."""

import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

with open(os.path.join(ROOT, "brand", "brand.json")) as f:
    brand = json.load(f)

required_brand = ["brand", "developer", "github_owner", "publisher_display_name", "namespace", "tagline"]
for k in required_brand:
    assert brand.get(k), f"Missing brand field: {k}"

assert brand["brand"] == "LYRA"
assert brand["developer"] == "Yakhrevan Sriramkumar"
assert brand["github_owner"] == "Yakhrevan"
assert brand["publisher_display_name"] == "LYRA Technologies"
assert brand["namespace"] == "io.github.yakhrevan.lyra"

with open(os.path.join(ROOT, "brand", "products.json")) as f:
    products = json.load(f)

for p in products.get("workstation_products", []):
    assert p.get("id") and p.get("lyra_name") and p.get("upstream") and p.get("license"), f"Invalid product: {p}"

assert os.path.isfile(os.path.join(ROOT, "assets", "logo", "lyratech-master.jpg")), "Missing master JPG logo"
assert os.path.isfile(os.path.join(ROOT, "assets", "logo", "lyra-logo.svg")), "Missing master SVG logo"

print(f"[PASS] Brand registry valid ({len(products['workstation_products'])} workstation products, {len(products['ecosystem_products'])} ecosystem products)")
