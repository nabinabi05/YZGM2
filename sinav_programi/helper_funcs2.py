# sinav_programi/helper_funcs.py
# ---------------------------------------------------------
"""Çizim ve yerleştirme yardımcıları

Fonksiyonlar
============
* **ciz_amfi1_oturma_plani**
* **ciz_custom_oturma_plani_v4**   (Derslik‎‑108)
* **ciz_amfi108_oturma_plani**     (Karma: Amfi‎‑1 + 108)

Her fonksiyon şu yapıyı döndürür:
    (fig, image_base64:str, assigned:list[dict])

`assigned` elemanları: `{ 'seat': seat_dict, 'ogrenci': {ad, soyad} }`
"""
from __future__ import annotations

import base64
from copy import deepcopy
from io import BytesIO
from typing import List, Tuple

import matplotlib
matplotlib.use("Agg")  # Sunucuda ekran yoksa
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import math

# ---------------------------------------------------------
# Ortak yardımcılar
# ---------------------------------------------------------

def _fig_to_base64(fig: "plt.Figure", dpi: int = 300) -> str:
    """Figure → base64 PNG."""
    buf = BytesIO()
    fig.savefig(buf, format="png", bbox_inches="tight", dpi=dpi)
    plt.close(fig)
    buf.seek(0)
    return base64.b64encode(buf.read()).decode("utf-8")

# ---------------------------------------------------------
# 1)  Amfi‎‑1
# ---------------------------------------------------------

def ciz_amfi1_oturma_plani(
    ogrenciler: List[dict],
    invigilators: List[str],
) -> Tuple["plt.Figure", str, List[dict]]:
    """Amfi‎‑1 salonu için oturma planı."""

    oncelikli = [("L", 0), ("L", 3), ("M", 0), ("M", 2), ("R", 0), ("R", 3)]
    per, rem = divmod(len(ogrenciler), len(oncelikli))
    quotas = {k: per for k in oncelikli}
    for i in range(rem):
        quotas[oncelikli[i]] += 1

    def generate_all_seats():
        seats = []
        for row in range(13):
            y = 28 - row * 3
            for col, x in enumerate([2, 6.5, 11, 15.5]):
                seats.append({"x": x, "y": y, "block": "L", "row": row, "col": col})
            for col, x in enumerate([24, 28.5, 33]):
                seats.append({"x": x, "y": y, "block": "M", "row": row, "col": col})
            for col, x in enumerate([42, 46.5, 51, 55.5]):
                seats.append({"x": x, "y": y, "block": "R", "row": row, "col": col})
        return seats

    all_seats = generate_all_seats()
    pool = ogrenciler.copy()
    assigned = []

    for b, c in oncelikli:
        choices = sorted([s for s in all_seats if s["block"] == b and s["col"] == c], key=lambda s: s["row"])
        for seat in choices[:quotas[(b, c)]]:
            if not pool:
                break
            assigned.append({"seat": seat, "ogrenci": pool.pop(0)})

    remaining = [s for s in all_seats if s not in [a["seat"] for a in assigned]]
    remaining.sort(key=lambda s: s["row"])
    for seat in remaining:
        if not pool:
            break
        assigned.append({"seat": seat, "ogrenci": pool.pop(0)})

    fig, ax = plt.subplots(figsize=(24, 14))
    ax.set_xlim(0, 90)
    ax.set_ylim(-10, 50)
    ax.axis("off")

    ax.add_patch(patches.Rectangle((25, 35.5), 18, 4, edgecolor="black", facecolor="lightgray", linewidth=1.5))
    ax.text(34, 37.5, "Tahta", ha="center", va="center", fontsize=12, weight="bold")

    counters = {"L": 1, "M": 1, "R": 1}
    colors = {"L": "lightgreen", "M": "white", "R": "khaki"}
    for s in all_seats:
        x, y, b = s["x"], s["y"], s["block"]
        lbl = f"{b}{counters[b]}"; counters[b] += 1
        ax.add_patch(patches.Rectangle((x, y), 4.2, 2.8, edgecolor="black", facecolor=colors[b]))
        match = next((a for a in assigned if a["seat"] == s), None)
        if match:
            o = match["ogrenci"]
            ax.text(x + 2.1, y + 1.2, f"{o['ad']} {o['soyad']}", ha="center", va="center", fontsize=7)
        else:
            ax.text(x + 2.1, y + 1.2, "Boş", ha="center", va="center", fontsize=6, color="gray")
        ax.text(x + 0.4, y + 2.1, lbl, ha="left", va="top", fontsize=7, weight="bold")

    gx, gy = 75, 45
    ax.text(gx, gy, "Gözetmenler:", fontsize=10, weight="bold", ha="left")
    for i, name in enumerate(invigilators):
        ax.text(gx, gy - (i + 1) * 1.2, name, fontsize=8, ha="left")

    sx, sy = 75, 30
    ax.text(sx, sy + 2, "Sınava Girecek Öğrenciler:", fontsize=10, weight="bold", ha="left")
    for i, a in enumerate(assigned):
        full = f"{a['ogrenci']['ad']} {a['ogrenci']['soyad']}"
        ax.text(sx, sy - (i + 1) * 1.0, f"{i+1}. {full}", fontsize=8, ha="left")

    ax._seats = all_seats
    img64 = _fig_to_base64(fig)
    return fig, img64, assigned

# ---------------------------------------------------------
# 2)  Derslik‎‑108 (Custom)
# ---------------------------------------------------------

def ciz_custom_oturma_plani_v4(
    ogrenciler: List[dict],
    invigilators: List[str],
) -> Tuple["plt.Figure", str, List[dict]]:
    """Derslik 108 için oturma planı."""

    def generate_custom_seats():
        seats = []
        for row in range(7):
            y = 29 - row * 3 - 4
            for col, x in enumerate([2, 6]):
                seats.append({"x": x, "y": y, "block": "S", "row": row, "col": col})
        for row in range(8):
            y = 28 - row * 3
            for col, x in enumerate([12, 16, 20]):
                seats.append({"x": x, "y": y, "block": "OS", "row": row, "col": col})
            for col, x in enumerate([28, 32, 36]):
                seats.append({"x": x, "y": y, "block": "OG", "row": row, "col": col})
        for row in range(8):
            y = 28 - row * 3
            for col, x in enumerate([44, 48]):
                seats.append({"x": x, "y": y, "block": "R", "row": row, "col": col})
        return seats

    all_seats = generate_custom_seats()
    oncelikli = [("S", 0), ("R", 1), ("OS", 0), ("OS", 2), ("OG", 0), ("OG", 2)]
    per, rem = divmod(len(ogrenciler), len(oncelikli))
    quotas = {k: per for k in oncelikli}
    for i in range(rem):
        quotas[oncelikli[i]] += 1

    pool = ogrenciler.copy()
    assigned = []
    for b, c in oncelikli:
        choices = sorted([s for s in all_seats if s["block"] == b and s["col"] == c], key=lambda s: s["row"])
        for seat in choices[:quotas[(b, c)]]:
            if not pool:
                break
            assigned.append({"seat": seat, "ogrenci": pool.pop(0)})

    remain = [s for s in all_seats if s not in [a["seat"] for a in assigned]]
    remain.sort(key=lambda s: (s["row"], s["block"], s["col"]))
    for seat in remain:
        if not pool:
            break
        assigned.append({"seat": seat, "ogrenci": pool.pop(0)})

    fig, ax = plt.subplots(figsize=(24, 18))
    ax.set_xlim(0, 80)
    ax.set_ylim(-25, 40)
    ax.axis("off")

    ax.add_patch(patches.Rectangle((20, 33.5), 20, 3.5, edgecolor="black", facecolor="lightgray", linewidth=1.5))
    ax.text(30, 35, "Tahta", ha="center", va="center", fontsize=12, weight="bold")

    renkler = {"S": "lightgreen", "OS": "lightblue", "OG": "lightyellow", "R": "khaki"}
    counters = {"S": 1, "OS": 1, "OG": 1, "R": 1}
    for seat in all_seats:
        x, y, b = seat["x"], seat["y"], seat["block"]
        ax.add_patch(patches.Rectangle((x, y), 3.5, 2.5, edgecolor="black", facecolor=renkler[b]))
        match = next((a for a in assigned if a["seat"] == seat), None)
        if match:
            o = match["ogrenci"]
            ax.text(x + 1.75, y + 1.2, f"{o['ad']} {o['soyad']}", ha="center", va="center", fontsize=7)
        else:
            ax.text(x + 1.75, y + 1.2, "Boş", ha="center", va="center", fontsize=6, color="gray")
        lbl = f"{b}{counters[b]}"; counters[b] += 1
        ax.text(x + 0.4, y + 2.1, lbl, ha="left", va="top", fontsize=7, weight="bold")

    sx, sy = 55, 30
    ax.text(sx, sy + 0.3, "Sınava Girecek Öğrenciler:", fontsize=12, weight="bold", ha="left")
    for i, a in enumerate(assigned):
        full = f"{a['ogrenci']['ad']} {a['ogrenci']['soyad']}"
        ax.text(sx, sy - (i + 1) * 0.9, f"{i+1}. {full}", fontsize=8, ha="left")

    gx, gy = 60, 38
    ax.text(gx, gy, "Gözetmenler:", fontsize=12, weight="bold", ha="left")
    for i, name in enumerate(invigilators):
        ax.text(gx, gy - (i + 1) * 1.1, name, fontsize=8, ha="left")

    ax._seats = all_seats
    img64 = _fig_to_base64(fig)
    return fig, img64, assigned
