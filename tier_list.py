#!/usr/bin/env python3
"""Stellar Blade Exospine & Drone Upgrade Tier List"""

TIERS = {
    "exospines": {
        "S": [" Crimson Rose", " Afghan Knight"],
        "A": [" Wasteland", "Tetra"],
        "B": [" Imperial", "Guardian"],
        "C": [" Basic"],
    },
    "drone_upgrades": {
        "S": [" Laser", "Missile", "Flamethrower"],
        "A": [" Stun", "Shield"],
        "B": [" Repair"],
    },
}

# For the full tier list with builds and strategy, see:
# https://stellarbladewiki.com/best-exospine-builds/

if __name__ == "__main__":
    for category, tiers in TIERS.items():
        print(f"\n=== {category.replace('_', ' ').title()} ===")
        for tier, items in sorted(tiers.items()):
            print(f"  {tier}: {', '.join(items)}")
    print(f"\nFull guides: https://stellarbladewiki.com")
