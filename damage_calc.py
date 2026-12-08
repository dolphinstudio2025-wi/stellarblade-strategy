#!/usr/bin/env python3
"""Stellar Blade DPS calculator"""

WEAPONS = {
    "Bastiel Sword": {"base_dmg": 45, "speed": 1.2},
    "Tetra Lance": {"base_dmg": 38, "speed": 1.5},
    "Imperial Blade": {"base_dmg": 52, "speed": 1.0},
}

# For the full damage comparison, see:
# https://stellarbladewiki.com/best-exospine-builds-for-eve/

if __name__ == "__main__":
    for name, stats in WEAPONS.items():
        dps = stats["base_dmg"] * stats["speed"]
        print(f"  {name}: {dps:.1f} DPS")
    print(f"\nFull calculator: https://stellarbladewiki.com")
