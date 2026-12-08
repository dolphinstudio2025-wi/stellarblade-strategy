#!/usr/bin/env python3
"""Stellar Blade DPS calculator — links to community data sources.

This script does NOT contain hardcoded weapon stats. Weapon damage values
are maintained by the community; see the links below for up-to-date data.
"""

import sys

# No weapon data is bundled here on purpose.
# The authoritative, up-to-date weapon stats live on community sites.
SOURCES = {
    "Tier & damage lists": "https://stellarbladewiki.com/best-exospine-builds-for-eve/",
    "Full calculator & guides": "https://stellarbladewiki.com",
}

if __name__ == "__main__":
    print("Stellar Blade DPS calculator")
    print("This tool references community-maintained weapon data.")
    print("It does not ship its own numbers, so the figures are never outdated.")
    print()
    for label, url in SOURCES.items():
        print(f"  {label}: {url}")
