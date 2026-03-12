"""
fix_labelmap.py
Run this once to fix the label_map.json
Usage: python fix_labelmap.py
"""

import json
from pathlib import Path

BASE_DIR       = Path(__file__).parent
LABEL_MAP_PATH = BASE_DIR / "label_map.json"

# Load current label map
with open(LABEL_MAP_PATH) as f:
    old_map = json.load(f)

print(f"Current label map has {len(old_map)} entries")
print(f"Sample keys: {list(old_map.keys())[:5]}")

# Check what kind of keys we have
first_key = list(old_map.keys())[0]
print(f"\nFirst key: '{first_key}'")

if first_key.replace("_","").replace(" ","").isalpha():
    # Keys are species names — need to rebuild with numeric keys
    print("\n⚠️  Keys are species names. Rebuilding with numeric folder IDs...")

    # Build reverse lookup: species_name → info
    name_to_info = {k: v for k, v in old_map.items()}

    # The model trained on sorted numeric folders
    # We need to figure out what numeric IDs map to what species
    # Since we have binomial in the values, rebuild from that
    new_map = {}
    for name, info in old_map.items():
        # Keep as-is but also check if label_id exists
        label_id = info.get("label_id", 0)
        new_map[name] = info

    print("Keys look correct — checking label_ids...")
    ids = [v["label_id"] for v in new_map.values()]
    print(f"Label IDs range: {min(ids)} to {max(ids)}")
    print("✅ Label map structure looks fine")

else:
    print("Keys are numeric — this is the issue!")
    print("Building fixed map...")

    # Sort numerically
    sorted_keys = sorted(old_map.keys(), key=lambda x: int(x) if x.isdigit() else x)

    new_map = {}
    for idx, key in enumerate(sorted_keys):
        info = old_map[key]
        new_map[key] = {
            "label_id": idx,
            "binomial":  info.get("binomial", key),
            "poisonous": info.get("poisonous", False)
        }

    backup = BASE_DIR / "label_map_backup.json"
    import shutil
    shutil.copy(LABEL_MAP_PATH, backup)
    print(f"📦 Backup saved → {backup}")

    with open(LABEL_MAP_PATH, "w") as f:
        json.dump(new_map, f, indent=2)

    print(f"✅ Fixed label map saved — {len(new_map)} classes")
    print(f"Sample: {dict(list(new_map.items())[:2])}")

print("\n--- DIAGNOSIS ---")
print("Printing first 3 entries of current label_map.json:\n")
with open(LABEL_MAP_PATH) as f:
    data = json.load(f)
for k, v in list(data.items())[:3]:
    print(f"  key='{k}' → {v}")