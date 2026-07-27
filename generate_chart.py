"""
generate_chart.py
Reproduces the North Indian Kundli chart for the Pune birth chart
using the exact planet/house data already present in the source PDF.
No astronomical values are recalculated or altered here — only the
visual presentation of the existing data is improved.
"""
import matplotlib.pyplot as plt
import matplotlib.patches as patches

# ---------------------------------------------------------------
# Exact data taken from the source notebook/PDF (Pune chart, the
# final self-contained chart with Zodiac + House columns)
# ---------------------------------------------------------------
planet_data = [
    {"Planet": "Sun",     "Longitude": 127.86, "Zodiac": "Leo",         "House": 8},
    {"Planet": "Moon",    "Longitude": 325.83, "Zodiac": "Aquarius",    "House": 2},
    {"Planet": "Mercury", "Longitude": 112.05, "Zodiac": "Cancer",      "House": 7},
    {"Planet": "Venus",   "Longitude": 152.69, "Zodiac": "Virgo",       "House": 9},
    {"Planet": "Mars",    "Longitude": 55.51,  "Zodiac": "Taurus",      "House": 5},
    {"Planet": "Jupiter", "Longitude": 250.00, "Zodiac": "Sagittarius", "House": 12},
    {"Planet": "Saturn",  "Longitude": 145.82, "Zodiac": "Leo",         "House": 8},
    {"Planet": "Rahu",    "Longitude": 338.47, "Zodiac": "Pisces",      "House": 3},
    {"Planet": "Ketu",    "Longitude": 158.47, "Zodiac": "Virgo",       "House": 9},
]

house_planets = {i: [] for i in range(1, 13)}
for row in planet_data:
    house_planets[row["House"]].append(row["Planet"][:2])

# ---------------------------------------------------------------
# Professional-styled North Indian diamond chart
# ---------------------------------------------------------------
NAVY = "#1a2744"
GOLD = "#b8860b"
LIGHT_GOLD = "#d4af37"
BG = "#fdfaf3"

fig, ax = plt.subplots(figsize=(7, 7))
fig.patch.set_facecolor(BG)
ax.set_facecolor(BG)
ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.set_aspect('equal')
ax.axis('off')

diamond = [(50, 100), (100, 50), (50, 0), (0, 50), (50, 100)]
ax.plot([p[0] for p in diamond], [p[1] for p in diamond], linewidth=2.2, color=NAVY, zorder=3)
ax.plot([50, 50], [0, 100], linewidth=1.6, color=NAVY, zorder=3)
ax.plot([0, 100], [50, 50], linewidth=1.6, color=NAVY, zorder=3)
ax.plot([0, 50], [50, 100], linewidth=1.6, color=NAVY, zorder=3)
ax.plot([50, 100], [100, 50], linewidth=1.6, color=NAVY, zorder=3)
ax.plot([100, 50], [50, 0], linewidth=1.6, color=NAVY, zorder=3)
ax.plot([50, 0], [0, 50], linewidth=1.6, color=NAVY, zorder=3)

# subtle fill for the four triangular corner houses (9,12,10,11) for depth
ax.fill(*zip(*diamond), color=BG, zorder=1)

positions = {
    1: (50, 75), 2: (75, 75), 3: (87, 50), 4: (75, 25),
    5: (50, 12), 6: (25, 25), 7: (12, 50), 8: (25, 75),
    9: (15, 88), 10: (15, 15), 11: (85, 15), 12: (85, 88),
}
house_num_offset = {
    1: (50, 87), 2: (80, 82), 3: (91, 50), 4: (80, 18),
    5: (50, 4), 6: (20, 18), 7: (8, 50), 8: (20, 82),
    9: (8, 95), 10: (8, 6), 11: (92, 6), 12: (92, 95),
}

for house, (x, y) in positions.items():
    hx, hy = house_num_offset[house]
    ax.text(hx, hy, str(house), ha='center', va='center',
            fontsize=9, color=GOLD, fontweight='bold', zorder=4)
    if house_planets[house]:
        text = "\n".join(house_planets[house])
        ax.text(x, y, text, ha='center', va='center',
                fontsize=11.5, fontweight='bold', color=NAVY, zorder=4)

ax.text(50, 97, "North Indian Kundli", ha='center', va='center',
         fontsize=15, fontweight='bold', color=NAVY, family='serif')
ax.text(50, -4, "Aditya Tarapur  •  31 July 2007  •  10:30 AM  •  Pune, Maharashtra, India",
         ha='center', va='center', fontsize=8.5, color="#555555")

plt.savefig("/home/claude/kundli_chart.png", dpi=300, bbox_inches="tight", facecolor=BG)
print("Chart saved.")
