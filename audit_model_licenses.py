#!/usr/bin/env python3
"""Audit VoiceStudio model_licenses.json for commercial vs non-commercial weights.

Works directly against VoiceStudio's bundled `backend/config/model_licenses.json`
(either from an installed VoiceStudio folder or a local clone of debpalash/VoiceStudio).

Usage:
  python audit_model_licenses.py path/to/model_licenses.json
  python audit_model_licenses.py path/to/model_licenses.json --only-safe
  python audit_model_licenses.py path/to/model_licenses.json --json
"""
import argparse
import json
from collections import Counter
from pathlib import Path

PERMISSIVE_KEYWORDS = ("apache-2.0", "mit", "bsd", "cc-by-4.0", "unlicense", "isc")


def classify_model(entry: dict) -> str:
    status = str(entry.get("commercial_status", "")).lower().strip()
    lic = str(entry.get("license", "")).lower().strip()
    if status == "noncommercial" or "cc-by-nc" in lic or "noncommercial" in lic or "non-commercial" in lic or "fish-audio-community-license" in lic:
        return "NON-COMMERCIAL"
    if status == "commercial" or any(k in lic for k in PERMISSIVE_KEYWORDS):
        if "custom" not in lic and "community" not in lic and "llama" not in lic:
            return "PERMISSIVE"
    return "REVIEW"


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit VoiceStudio model_licenses.json commercial safety")
    parser.add_argument("licenses_json", help="Path to backend/config/model_licenses.json")
    parser.add_argument("--only-safe", action="store_true", help="Print only permissive Apache-2.0/MIT/BSD/CC-BY-4.0 models")
    parser.add_argument("--json", action="store_true", help="Output structured JSON summary")
    args = parser.parse_args()

    path = Path(args.licenses_json)
    if not path.exists():
        raise SystemExit(f"File not found: {path}")

    data = json.loads(path.read_text(encoding="utf-8-sig"))
    models = data.get("models", data if isinstance(data, list) else [])

    buckets: dict[str, list[dict]] = {"NON-COMMERCIAL": [], "PERMISSIVE": [], "REVIEW": []}
    lic_counts = Counter()

    for m in models:
        cat = classify_model(m)
        lic = str(m.get("license", "unknown"))
        lic_counts[lic] += 1
        buckets[cat].append({
            "id": m.get("id", ""),
            "license": lic,
            "commercial_status": m.get("commercial_status", ""),
            "notes": m.get("notes", ""),
        })

    if args.json:
        print(json.dumps({
            "total": len(models),
            "counts": {k: len(v) for k, v in buckets.items()},
            "top_licenses": lic_counts.most_common(12),
            "buckets": buckets,
        }, indent=2))
        return 0

    print(f"Total configured models: {len(models)}")
    print(f"  PERMISSIVE (Apache-2.0 / MIT / BSD / CC-BY-4.0): {len(buckets['PERMISSIVE'])}")
    print(f"  NON-COMMERCIAL (CC-BY-NC / NC community):        {len(buckets['NON-COMMERCIAL'])}")
    print(f"  CUSTOM / REVIEW REQUIRED:                        {len(buckets['REVIEW'])}")
    print()

    if not args.only_safe:
        print("=== NON-COMMERCIAL MODELS (AVOID FOR MONETIZED / CLIENT OUTPUT) ===")
        for item in buckets["NON-COMMERCIAL"]:
            print(f"  [X] {item['id']:<52} | {item['license']}")
        print()

    print("=== PERMISSIVE COMMERCIAL-FRIENDLY MODELS ===")
    for item in buckets["PERMISSIVE"]:
        print(f"  [+] {item['id']:<52} | {item['license']}")

    if not args.only_safe and buckets["REVIEW"]:
        print("\n=== CUSTOM / REVIEW LICENSE TERMS BEFORE COMMERCIAL USE ===")
        for item in buckets["REVIEW"]:
            print(f"  [?] {item['id']:<52} | {item['license']}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
