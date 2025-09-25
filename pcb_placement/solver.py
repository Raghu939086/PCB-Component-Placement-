"""
Solver for PCB Component Placement Assignment
---------------------------------------------
This script generates a valid PCB component placement
satisfying all hard constraints. It uses utils.py functions
for validation, scoring, and plotting.

Algorithm:
1. Place edge-constrained components first (USB, MB1, MB2).
2. Try multiple candidate placements for Microcontroller near center.
3. For each Microcontroller, try placing Crystal within 10 units.
4. Validate constraints -> accept if all pass.
"""

import random
from utils import validate_placement, score_placement, plot_placement

BOARD_W, BOARD_H = 50, 50


def generate_candidate():
    """Generate a candidate placement dictionary."""
    placement = {}

    # USB_CONNECTOR (5x5) at top edge, random x
    usb_x = random.randint(0, BOARD_W - 5)
    placement['USB_CONNECTOR'] = {'x': usb_x, 'y': 0, 'w': 5, 'h': 5}

    # MIKROBUS_CONNECTOR_1 (5x15) left edge
    mb1_y = random.randint(0, BOARD_H - 15)
    placement['MIKROBUS_CONNECTOR_1'] = {'x': 0, 'y': mb1_y, 'w': 5, 'h': 15}

    # MIKROBUS_CONNECTOR_2 (5x15) right edge, same orientation as MB1
    mb2_y = mb1_y
    placement['MIKROBUS_CONNECTOR_2'] = {'x': BOARD_W - 5, 'y': mb2_y, 'w': 5, 'h': 15}

    # MICROCONTROLLER (5x5) - try near center
    mc_x = random.randint(18, 27)  # around center
    mc_y = random.randint(18, 27)
    placement['MICROCONTROLLER'] = {'x': mc_x, 'y': mc_y, 'w': 5, 'h': 5}

    # CRYSTAL (5x5) within 10 units of Microcontroller
    cx = mc_x + random.randint(-8, 8)
    cy = mc_y + random.randint(-8, 8)
    cx = max(0, min(BOARD_W - 5, cx))
    cy = max(0, min(BOARD_H - 5, cy))
    placement['CRYSTAL'] = {'x': cx, 'y': cy, 'w': 5, 'h': 5}

    return placement


def generate_valid_placement(max_tries=5000):
    """Try multiple candidates until one satisfies all constraints."""
    for _ in range(max_tries):
        placement = generate_candidate()
        if validate_placement(placement):
            return placement
    return None


if __name__ == "__main__":
    print("🔧 Searching for valid placement...")
    placement = generate_valid_placement()

    if placement:
        print("✅ Found valid placement!")
        score_placement(placement)
        plot_placement(placement)
    else:
        print("❌ Could not find valid placement within tries.")
