# sinav_programi/helper_funcs.py

from __future__ import annotations

import base64
from io import BytesIO
from typing import List, Tuple

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from PIL import Image

def ciz_amfi1_oturma_plani(ogrenciler, invigilators):
    """
    Amfi-1 salonu için oturma planı ve gözetmen/öğrenci listesi.
    - ogrenciler: [{'ad':…, 'soyad':…}, …]
    - invigilators: ['Ad Soyad', …]
    Returns: (fig, image_base64, assigned)
    """
    # 1) Öncelikli kolon kotaları
    oncelikli = [('L',0),('L',3),('M',0),('M',2),('R',0),('R',3)]
    per  = len(ogrenciler)//len(oncelikli)
    rem  = len(ogrenciler)%len(oncelikli)
    quotas = {k: per for k in oncelikli}
    for i in range(rem):
        quotas[oncelikli[i]] += 1

    # 2) Tüm koltukları üret
    def generate_all_seats():
        seats = []
        for row in range(13):
            y = 28 - row*3
            for col, x in enumerate([2,6.5,11,15.5]):
                seats.append({'x':x,'y':y,'block':'L','row':row,'col':col})
            for col, x in enumerate([24,28.5,33]):
                seats.append({'x':x,'y':y,'block':'M','row':row,'col':col})
            for col, x in enumerate([42,46.5,51,55.5]):
                seats.append({'x':x,'y':y,'block':'R','row':row,'col':col})
        return seats

    all_seats = generate_all_seats()

    # 3) Öncelikli yerleştirme
    pool     = ogrenciler.copy()
    assigned = []
    for b,c in oncelikli:
        choices = sorted([s for s in all_seats if s['block']==b and s['col']==c],
                         key=lambda s:s['row'])
        for seat in choices[:quotas[(b,c)]]:
            if not pool: break
            assigned.append({'seat':seat,'ogrenci':pool.pop(0)})

    # 4) Kalan öğrencileri sırayla doldur
    remaining = [s for s in all_seats if s not in [a['seat'] for a in assigned]]
    remaining.sort(key=lambda s:s['row'])
    for seat in remaining:
        if not pool: break
        assigned.append({'seat':seat,'ogrenci':pool.pop(0)})

    # 5) Çizim
    fig, ax = plt.subplots(figsize=(24,14))
    ax.set_xlim(0,90); ax.set_ylim(-10,50); ax.axis('off')
    # Tahta
    ax.add_patch(patches.Rectangle((25,35.5),18,4, edgecolor='black', facecolor='lightgray', linewidth=1.5))
    ax.text(34,37.5,"Tahta",ha='center',va='center',fontsize=12,weight='bold')

    # Koltukları çiz + numara + öğrenci
    counters = {'L':1,'M':1,'R':1}
    colors   = {'L':'lightgreen','M':'white','R':'khaki'}
    for s in all_seats:
        x,y,b = s['x'],s['y'],s['block']
        lbl = f"{b}{counters[b]}"; counters[b]+=1
        ax.add_patch(patches.Rectangle((x,y),4.2,2.8, edgecolor='black', facecolor=colors[b]))
        m = next((a for a in assigned if a['seat']==s), None)
        if m:
            o = m['ogrenci']
            ax.text(x+2.1,y+1.2,f"{o['ad']} {o['soyad']}",ha='center',va='center',fontsize=7)
        else:
            ax.text(x+2.1,y+1.2,"Boş",ha='center',va='center',fontsize=6,color='gray')
        ax.text(x+0.4,y+2.1,lbl,ha='left',va='top',fontsize=7,weight='bold')

    # 6) Sağ üstte gözetmenler
    gx, gy = 75, 45
    ax.text(gx,gy,"Gözetmenler:", fontsize=10, weight='bold', ha='left')
    for i,name in enumerate(invigilators):
        ax.text(gx, gy-(i+1)*1.2, name, fontsize=8, ha='left')

    # 7) Sağ altta öğrenci listesi
    sx, sy = 75, 30
    ax.text(sx,sy+2,"Sınava Girecek Öğrenciler:", fontsize=10, weight='bold', ha='left')
    for i,a in enumerate(assigned):
        full = f"{a['ogrenci']['ad']} {a['ogrenci']['soyad']}"
        ax.text(sx, sy-(i+1)*1.0, f"{i+1}. {full}", fontsize=8, ha='left')

    # 8) Base64’e çevir
    buf = BytesIO()
    fig.savefig(buf, format='png', bbox_inches='tight', dpi=300)
    plt.close(fig)
    buf.seek(0)
    img64 = base64.b64encode(buf.read()).decode('utf-8')
    return fig, img64, assigned


def ciz_custom_oturma_plani_v4(ogrenciler, invigilators):
    """
    Amfi-1 dışındaki salonlar için.
    Aynı şekilde invigilators da sağ üstte basılır.
    """
    # 1) Koltukları üret (S, OS, OG, R blokları)
    def generate_custom_seats():
        seats = []
        # S
        for row in range(7):
            y = 29 - row*3 - 4
            for col, x in enumerate([2,6]):
                seats.append({'x':x,'y':y,'block':'S','row':row,'col':col})
        # OS & OG
        for row in range(8):
            y = 28 - row*3
            for col,x in enumerate([12,16,20]):
                seats.append({'x':x,'y':y,'block':'OS','row':row,'col':col})
            for col,x in enumerate([28,32,36]):
                seats.append({'x':x,'y':y,'block':'OG','row':row,'col':col})
        # R
        for row in range(8):
            y = 28 - row*3
            for col,x in enumerate([44,48]):
                seats.append({'x':x,'y':y,'block':'R','row':row,'col':col})
        return seats

    all_seats = generate_custom_seats()

    # 2) Öncelikli kolon kotası
    oncelikli = [('S',0),('R',1),('OS',0),('OS',2),('OG',0),('OG',2)]
    per = len(ogrenciler)//len(oncelikli)
    rem = len(ogrenciler)%len(oncelikli)
    quotas = {k:per for k in oncelikli}
    for i in range(rem):
        quotas[ oncelikli[i] ] += 1

    # 3) Yerleştirme
    pool     = ogrenciler.copy()
    assigned = []
    for b,c in oncelikli:
        choices = sorted([s for s in all_seats if s['block']==b and s['col']==c],
                         key=lambda s:s['row'])
        for seat in choices[:quotas[(b,c)]]:
            if not pool: break
            assigned.append({'seat':seat,'ogrenci':pool.pop(0)})

    # 4) Kalan
    remaining = [s for s in all_seats if s not in [a['seat'] for a in assigned]]
    remaining.sort(key=lambda s:(s['row'],s['block'],s['col']))
    for seat in remaining:
        if not pool: break
        assigned.append({'seat':seat,'ogrenci':pool.pop(0)})

    # 5) Çizim
    fig, ax = plt.subplots(figsize=(24,18))
    ax.set_xlim(0,80); ax.set_ylim(-25,40); ax.axis('off')
    # Tahta
    ax.add_patch(patches.Rectangle((20,33.5),20,3.5, edgecolor='black',facecolor='lightgray',linewidth=1.5))
    ax.text(30,35,"Tahta",ha='center',va='center',fontsize=12,weight='bold')

    renkler = {'S':'lightgreen','OS':'lightblue','OG':'lightyellow','R':'khaki'}
    counters = {'S':1,'OS':1,'OG':1,'R':1}
    for seat in all_seats:
        x,y = seat['x'],seat['y']; b=seat['block']
        ax.add_patch(patches.Rectangle((x,y),3.5,2.5,edgecolor='black',facecolor=renkler[b]))
        m = next((a for a in assigned if a['seat']==seat), None)
        if m:
            o=m['ogrenci']; ax.text(x+1.75,y+1.2,f"{o['ad']} {o['soyad']}",ha='center',va='center',fontsize=7)
        else:
            ax.text(x+1.75,y+1.2,"Boş",ha='center',va='center',fontsize=6,color='gray')
        lbl=f"{b}{counters[b]}"; counters[b]+=1
        ax.text(x+0.4,y+2.1,lbl,ha='left',va='top',fontsize=7,weight='bold')

    # 6) Sağa öğrenci listesi
    sx, sy = 55,30
    ax.text(sx,sy+0.3,"Sınava Girecek Öğrenciler:",fontsize=12,weight='bold',ha='left')
    for i,a in enumerate(assigned):
        full=f"{a['ogrenci']['ad']} {a['ogrenci']['soyad']}"
        ax.text(sx, sy-(i+1)*0.9, f"{i+1}. {full}", fontsize=8,ha='left')

    # 7) Sağa gözetmenler
    gx, gy = 60,38
    ax.text(gx,gy,"Gözetmenler:",fontsize=12,weight='bold',ha='left')
    for i,name in enumerate(invigilators):
        ax.text(gx,gy-(i+1)*1.1,name,fontsize=8,ha='left')

    # 8) Base64
    buf=BytesIO()
    fig.savefig(buf,format='png',bbox_inches='tight',dpi=300)
    plt.close(fig)
    buf.seek(0)
    img64=base64.b64encode(buf.read()).decode('utf-8')
    return fig, img64, assigned

def ciz_birlesik_amfi108_plani(
    ogrenciler: List[dict], invigilators: List[str]
) -> Tuple[None, str, List[dict]]:
    """143 öğrenciyi Amfi‑1’e, kalan 78’i 108’e atar.

    * İki salon için ayrı figürler üretir (1440×840 & 1280×960 vb.)
    * Pillow ile yanyana yapıştırır – böylece tek PNG / tek Base64 döner.
    * Matplotlib Figure objesi döndürmez (None) – çağıran close etmesin.
    """

    # Split cohort
    amfi_students  = ogrenciler[:143]
    room108_studs  = ogrenciler[143:]

    # Draw separately
    fig1, img64_1, assign1 = ciz_amfi1_oturma_plani(amfi_students, invigilators)
    fig2, img64_2, assign2 = ciz_custom_oturma_plani_v4(room108_studs, invigilators)

    # Decode Base64 → Pillow Images
    img1 = Image.open(BytesIO(base64.b64decode(img64_1))).convert("RGB")
    img2 = Image.open(BytesIO(base64.b64decode(img64_2))).convert("RGB")

    # Put side‑by‑side (max height)
    max_h = max(img1.height, img2.height)
    total_w = img1.width + img2.width
    combo = Image.new("RGB", (total_w, max_h), "white")
    combo.paste(img1, (0, 0))
    combo.paste(img2, (img1.width, 0))

    # Encode back to Base64
    buf = BytesIO()
    combo.save(buf, format="PNG", dpi=(300, 300))
    img64_combined = base64.b64encode(buf.getvalue()).decode()

    # Caller doesn’t need figs; close to free memory
    import matplotlib.pyplot as _plt
    _plt.close(fig1)
    _plt.close(fig2)

    return None, img64_combined, assign1 + assign2
