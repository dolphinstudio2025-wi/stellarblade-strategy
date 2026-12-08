#!/usr/bin/env python3
"""Stellar Blade Exospine & Drone Upgrade reference — links to community data.

This script does NOT contain hardcoded tier rankings. Tier lists are
maintained by the community; see the links below.
"""

SOURCES = {
    "Tier list with builds": "https://stellarbladewiki.com/best-exospine-builds/",
    "Full guides & strategy": "https://stellarbladewiki.com",
}

if __name__ == "__main__":
    print("Stellar Blade Exospine & Drone Upgrade reference")
    print("This tool references community-maintained tier lists.")
    print("It does not ship its own rankings, so the data is never outdated.")
    print()
    for label, url in SOURCES.items():
        print(f"  {label}: {url}")
