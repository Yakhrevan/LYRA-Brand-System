#!/usr/bin/env python3
"""Validate LYRA-Brand-System registries, schemas, SVG/XML well-formedness, and generated PNG assets."""

import json
import os
import xml.etree.ElementTree as ET

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

with open(os.path.join(ROOT, "brand", "brand.json")) as f:
    brand = json.load(f)
with open(os.path.join(ROOT, "schemas", "brand.schema.json")) as f:
    brand_schema = json.load(f)
with open(os.path.join(ROOT, "brand", "products.json")) as f:
    products = json.load(f)

for k in brand_schema["required"]:
    assert brand.get(k), f"Missing brand field: {k}"
assert brand["brand"] == "LYRA"
assert brand["developer"] == "Yakhrevan Sriramkumar"
assert brand["github_owner"] == "Yakhrevan"
assert brand["publisher_display_name"] == "LYRA Technologies"
assert brand["namespace"] == "io.github.yakhrevan.lyra"

for p in products.get("workstation_products", []):
    assert all(p.get(k) for k in ("id", "lyra_name", "upstream", "desktop_id", "license", "category")), p

for p in products.get("ecosystem_products", []):
    assert all(p.get(k) for k in ("id", "lyra_name", "repo", "platform")), p

# Validate all SVG and XML files
xml_count = 0
for base, _, files in os.walk(os.path.join(ROOT, "assets")):
    for fn in files:
        if fn.endswith((".svg", ".xml")):
            ET.parse(os.path.join(base, fn))
            xml_count += 1

for req in (
    "assets/logo/lyratech-master.jpg",
    "assets/logo/lyra-logo.svg",
    "assets/png/lyra-128.png",
    "assets/web/favicon.ico",
    "assets/web/icon-192.png",
    "assets/web/icon-512.png",
    "assets/android/ic_lyra_foreground.xml",
    "assets/android/ic_lyra_monochrome.xml",
    "SHA256SUMS",
):
    assert os.path.isfile(os.path.join(ROOT, req)), f"Missing required asset: {req}"

print(f"[PASS] Brand system valid ({len(products['workstation_products'])} workstation, {len(products['ecosystem_products'])} ecosystem, {xml_count} SVG/XML validated)")