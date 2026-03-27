from django.shortcuts import render, redirect, get_object_or_404
from .forms import SinavDerslikForm
from .models import Sinav
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from io import BytesIO
import os

from django.conf import settings

@login_required
def sinav_ekle(request):
    if request.user.role not in ['baskan', 'sekreter']:
        return HttpResponseForbidden("Yetkisiz erişim.")

    form = SinavDerslikForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('tarih_belirle')

    sinavlar = Sinav.objects.select_related('ders').order_by('tarih', 'saat')
    return render(request, 'sinav_programi/tarih_belirle.html', {
        'form': form,
        'sinavlar': sinavlar
    })

@login_required
def sinav_sil(request, pk):
    if request.user.role not in ['baskan', 'sekreter']:
        return HttpResponseForbidden("Yetkisiz erişim.")

    sinav = get_object_or_404(Sinav, pk=pk)
    sinav.delete()
    return redirect('tarih_belirle')




from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .forms import GozetmenAtamaForm
from .models import GozetmenAtama

@login_required
def gozetmen_atama(request):
    if request.user.role not in ['baskan', 'sekreter']:
        return HttpResponseForbidden("Yetkisiz erişim.")

    form = GozetmenAtamaForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('gozetmen_atama')

    atamalar = GozetmenAtama.objects.select_related('sinav', 'gozetmen')
    return render(request, 'sinav_programi/gozetmen_atama.html', {
        'form': form,
        'atamalar': atamalar
    })



from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .models import GozetmenAtama

@login_required
def gozetmen_sil(request, pk):
    if request.user.role not in ['baskan', 'sekreter']:
        return HttpResponseForbidden("Yetkisiz erişim.")
    
    atama = get_object_or_404(GozetmenAtama, pk=pk)
    atama.delete()
    return redirect('gozetmen_atama')  # bu url adı form sayfanın url'i olmalı





import matplotlib.pyplot as plt
import matplotlib.patches as patches
import random
from io import BytesIO
from django.http import HttpResponse
from ders_programi.models import Student  # Kendi model adını kullan

import matplotlib
matplotlib.use('Agg')  # Arka planda çizim için

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import random
from io import BytesIO
import base64

from django.shortcuts import render


from django.shortcuts import render, get_object_or_404, redirect
from ders_programi.models import Student, Derslik
from .models import Sinav
from .forms import SinavOturmaPlaniForm
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import random
from io import BytesIO
import base64

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import random
from io import BytesIO
import base64

from django.shortcuts import render
from .models import Sinav
from ders_programi.models import Student
from .forms import SinavOturmaPlaniForm

from .helper_funcs import ciz_custom_oturma_plani_v4, ciz_amfi1_oturma_plani

# helper_funcs.py

import matplotlib.pyplot as plt
import matplotlib.patches as patches
from io import BytesIO
import base64
# sinav_programi/views.py

import random, base64
from io import BytesIO

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

from django.shortcuts import render
from django.http import HttpResponse

from .forms import SinavOturmaPlaniForm
from .models import Sinav, GozetmenAtama
from ders_programi.models import Student

from .helper_funcs import ciz_custom_oturma_plani_v4, ciz_amfi1_oturma_plani

from django.shortcuts import render
from django.http import HttpResponse
from io import BytesIO
import random, base64
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches

from .forms import SinavOturmaPlaniForm
from .models import Sinav, GozetmenAtama
from ders_programi.models import Student

# helper_funcs içinde tanımlı:
from .helper_funcs import ciz_amfi1_oturma_plani, ciz_custom_oturma_plani_v4

import random, base64, io
from django.shortcuts import render
from django.http import HttpResponse
from io import BytesIO
from PIL import Image

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches

from .forms import SinavOturmaPlaniForm
from .models import Sinav, GozetmenAtama
from ders_programi.models import Student
from .helper_funcs import ciz_amfi1_oturma_plani, ciz_custom_oturma_plani_v4

# sinav_programi/views.py
import io, base64, random
from PIL import Image
from io import BytesIO
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, HttpResponseForbidden
from django.contrib import messages

from .models import Sinav, GozetmenAtama
from ders_programi.models import Student  # ← doğru model
from .forms import SinavOturmaPlaniForm
from .helper_funcs import ciz_amfi1_oturma_plani, ciz_custom_oturma_plani_v4

import os, io, base64, random
from django.conf import settings
from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from .forms import SinavOturmaPlaniForm
from .models import Sinav, GozetmenAtama
from ders_programi.models import Student
from PIL import Image
from io import BytesIO
from .helper_funcs import ciz_amfi1_oturma_plani, ciz_custom_oturma_plani_v4

# sinav_programi/views.py

import os
import io
import base64
import random
from io import BytesIO
from PIL import Image
from django.conf import settings
from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required

from .forms import SinavOturmaPlaniForm
from .models import Sinav, GozetmenAtama
from ders_programi.models import Student
from .helper_funcs import ciz_amfi1_oturma_plani, ciz_custom_oturma_plani_v4

# sinav_programi/views.py

import os, io, base64
from django.conf import settings
from django.http import HttpResponse
from PIL import Image
from .models import Sinav, GozetmenAtama
from ders_programi.models import Student
from .forms import SinavOturmaPlaniForm
from .helper_funcs import ciz_amfi1_oturma_plani, ciz_custom_oturma_plani_v4

# sinav_programi/views.py

import os, io, random, base64
from django.conf import settings
from django.http import HttpResponse
from django.shortcuts import render
from .models import Sinav, GozetmenAtama
from ders_programi.models import Student
from .forms import SinavOturmaPlaniForm
from .helper_funcs import ciz_amfi1_oturma_plani, ciz_custom_oturma_plani_v4
import matplotlib.pyplot as plt
from io import BytesIO

# sinav_programi/views.py

import os, io, random, base64
from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, HttpResponseForbidden
from django.shortcuts import render
from .models import Sinav, GozetmenAtama
from ders_programi.models import Student
from .forms import SinavOturmaPlaniForm
from .helper_funcs import ciz_amfi1_oturma_plani, ciz_custom_oturma_plani_v4
from io import BytesIO
import matplotlib.pyplot as plt
# sinav_programi/views.py

import os, random, base64, io
from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, HttpResponseForbidden
from django.shortcuts import render
from io import BytesIO
import matplotlib.pyplot as plt

from .models import Sinav, GozetmenAtama
from ders_programi.models import Student
from .forms import SinavOturmaPlaniForm
from .helper_funcs import ciz_amfi1_oturma_plani, ciz_custom_oturma_plani_v4

# sinav_programi/views.py

import os, random, base64
from io import BytesIO
from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, HttpResponseForbidden
from django.shortcuts import render
import matplotlib.pyplot as plt

from .models import Sinav, GozetmenAtama
from ders_programi.models import Student
from .forms import SinavOturmaPlaniForm
from .helper_funcs import ciz_amfi1_oturma_plani, ciz_custom_oturma_plani_v4

# sinav_programi/views.py

import os, random, base64
from io import BytesIO
from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, HttpResponseForbidden
from django.shortcuts import render
import matplotlib.pyplot as plt

from .models import Sinav, GozetmenAtama
from ders_programi.models import Student
from .forms import SinavOturmaPlaniForm
from .helper_funcs import ciz_amfi1_oturma_plani, ciz_custom_oturma_plani_v4

# sinav_programi/views.py

import os
import random
import base64
from io import BytesIO
from PIL import Image

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, HttpResponseForbidden
from django.shortcuts import render, get_object_or_404, redirect

from .forms import SinavOturmaPlaniForm
from .models import Sinav, GozetmenAtama
from ders_programi.models import Student
from .helper_funcs import ciz_amfi1_oturma_plani, ciz_custom_oturma_plani_v4


from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, HttpResponseForbidden
from django.contrib.auth.decorators import login_required
from django.conf import settings
from django.contrib import messages
from django.utils.text import slugify

from io import BytesIO
from PIL import Image
import base64, random, os, matplotlib
matplotlib.use("Agg")

from .models              import Sinav, GozetmenAtama
from .forms               import SinavDerslikForm
from ders_programi.models  import Student
from ders_programi.models import OgretimAtama
from .helper_funcs         import (
    ciz_amfi1_oturma_plani,
    ciz_custom_oturma_plani_v4,
)

# İLERİDE: Birleştirilmiş plan için tek fonksiyon yazılabilir.

@login_required
def sinav_oturma_plani(request):
    """
    Amfi / OD108 / Amfi+OD108 oturma planı oluşturur.
    • Oda kapasitesini aşarsa kullanıcıya uyarı verir.
    • Tek salon seçildiyse PDF çıktısı oluşturulabilir.
    """
    if request.user.role not in ("baskan", "sekreter"):
        return HttpResponseForbidden("Yetkisiz erişim.")

    form    = SinavOturmaPlaniForm(request.POST or None)
    figs    = []      # oluşturulan matplotlib Figure nesneleri
    images  = []      # base64 PNG dizisi (template'te <img> ile gösterilecek)
    seats   = []      # atanan koltuk listesi [{"ogrenci": .., "koltuk": ..}, ...]

    if request.method == "POST" and form.is_valid():
        sinav       = form.cleaned_data["sinav"]
        room_option = form.cleaned_data["room_option"]    # "AMFI" | "OD108" | "BOTH"
        export      = request.POST.get("export", "image") # "image" | "pdf"

        # ────────────────────────────────────────────────────────────────
        # 1) Öğrenci listesi + kapasite kontrolü
        # ────────────────────────────────────────────────────────────────
        ogrenciler = list(
            Student.objects
            .filter(ogrenciders__ders=sinav.ders)
            .values("ad", "soyad")
        )
        random.shuffle(ogrenciler)

        capacity_map = {"AMFI": 143, "OD108": 78, "108": 78, "BOTH": 221}
        capacity     = capacity_map[room_option]

        # ───────────────── Derslik ata/oluştur ─────────────────
        derslik_map = {
            "AMFI" : "Amfi-1",
            "OD108": "OD108",
            "108"  : "OD108",
            "BOTH" : "Amfi-1 + OD108",          # gerçek birleşik derslik adı
            }
        derslik_name = derslik_map[room_option]
        derslik_obj, _ = Derslik.objects.get_or_create(
            ad=derslik_name,
            defaults={"kapasite": capacity_map[room_option]}
            )
        sinav.derslik = derslik_obj
        sinav.save(update_fields=["derslik"])
        # ───────────────────────────────────────────────────────
        if len(ogrenciler) > capacity:
            messages.error(
                request,
                f"Öğrenci sayısı ({len(ogrenciler)}) seçilen dersliğin kapasitesini "
                f"aşıyor ({capacity}). Lütfen farklı bir derslik seçin."
            )
            return render(request, "sinav_programi/sinav_oturma_plani.html", {"form": form})

        # ────────────────────────────────────────────────────────────────
        # 2) Gözetmen listesi
        # ────────────────────────────────────────────────────────────────
        atamalar_qs = (
            GozetmenAtama.objects.filter(sinav=sinav)
            .select_related("gozetmen")
            )
        invigilators = [a.gozetmen.get_full_name() for a in atamalar_qs]
        if not invigilators:
            # sinav.ders’e bağlı öğretim elemanlarını çek
            hocalar = [
                oa.ogretim_elemani             # <— CustomUser nesnesi
                for oa in OgretimAtama.objects.filter(ders=sinav.ders)
                ]
            for h in hocalar:
                GozetmenAtama.objects.get_or_create(sinav=sinav, gozetmen=h)
                invigilators = [h.get_full_name() for h in hocalar]

        # ────────────────────────────────────────────────────────────────
        # 3) Oturma planı çizimi
        # ────────────────────────────────────────────────────────────────
        if room_option == "AMFI":
            fig, img64, seats = ciz_amfi1_oturma_plani(ogrenciler, invigilators)
            figs.append(fig);  images.append(img64)

        elif room_option in ("108", "OD108"):
            fig, img64, seats = ciz_custom_oturma_plani_v4(ogrenciler, invigilators)
            figs.append(fig);  images.append(img64)

        else:  # BOTH – önce Amfi (kenar 78), sonra OD108 (kenar 78)
            EDGE_AMFI  = 78
            fig1, img64_1, seats1 = ciz_amfi1_oturma_plani(ogrenciler[:EDGE_AMFI], invigilators)
            fig2, img64_2, seats2 = ciz_custom_oturma_plani_v4(ogrenciler[EDGE_AMFI:], invigilators)
            figs.extend([fig1, fig2]);  images.extend([img64_1, img64_2]);  seats = seats1 + seats2

        # ────────────────────────────────────────────────────────────────
        # 4) PDF dışa aktarma (yalnızca tek salon seçildiyse)
        # ────────────────────────────────────────────────────────────────
        if export == "pdf":
            if not images:                          # güvenlik
                messages.error(request, "Önce oturma planını oluşturun.")
                return render(request, "sinav_programi/sinav_oturma_plani.html", {"form": form})
            # PNG → PIL.Image listesi
            pil_pages = [
                Image.open(BytesIO(base64.b64decode(b64))).convert("RGB")
                for b64 in images
                ]
            pdf_buf = BytesIO()
            # İlk sayfa ana PDF; diğerleri append_images ile eklenir
            pil_pages[0].save(
                pdf_buf,
                format="PDF",
                resolution=300.0,
                save_all=True,
                append_images=pil_pages[1:]
                )
            pdf_bytes = pdf_buf.getvalue()
            save_dir = os.path.join(settings.MEDIA_ROOT, "oturma_planlari")
            os.makedirs(save_dir, exist_ok=True)
            ders   = slugify(sinav.ders.kod)          # örn. YZM101  → yzm101
            tur    = slugify(sinav.sinav_turu)        # örn. Final   → final
            oda    = slugify(room_option)             # örn. AMFI    → amfi
            fname  = f"{sinav.id}_{ders}_{tur}_{oda}.pdf"
            with open(os.path.join(save_dir, fname), "wb") as fp:
                fp.write(pdf_bytes)
                resp = HttpResponse(pdf_bytes, content_type="application/pdf")
                resp["Content-Disposition"] = f"attachment; filename={fname}"
                return resp

        # Bellek sızıntısını önlemek için fig'leri kapat
        from matplotlib import pyplot as _plt
        for f in figs:
            _plt.close(f)

    # ───────────────────────────────────────────────────────────────────
    # GET isteği veya form hatalı → form + varsa üretilen img / seat bilgisi
    # ───────────────────────────────────────────────────────────────────
    context = {
        "form"       : form,
        "image_list" : images,  # liste (tek veya iki eleman)
        "seats"      : seats,
    }
    return render(request, "sinav_programi/sinav_oturma_plani.html", context)

from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .models import GozetmenAtama

@login_required
def ogretim_sinav_programi(request):
    # Sadece öğretim elemanları görebilsin
    if request.user.role != 'ogretim':
        return HttpResponseForbidden("Yetkisiz erişim.")

    # Bu kullanıcıya atanmış tüm sınavlar
    atamalar = (
        GozetmenAtama.objects
        .filter(gozetmen=request.user)
        .select_related('sinav__ders', 'sinav__derslik')
        .order_by('sinav__tarih', 'sinav__saat')
    )

    # atamalar içinden sadece sinav objelerini alıyoruz
    sinavlar = [a.sinav for a in atamalar]

    return render(request, 'sinav_programi/ogretim_sinav_programi.html', {
        'sinavlar': sinavlar
    })





# sinav_programi/views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.contrib import messages

from .models import Sinav, GozetmenAtama, ExamNote
from .forms import ExamNoteForm

from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden

from .models import GozetmenAtama

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.contrib import messages

from .models import GozetmenAtama, ExamNote
from .forms import ExamNoteForm

@login_required
def gozetmen_sinav_programi(request):
    if request.user.role != 'ogretim':
        return HttpResponseForbidden("Bu sayfa yalnızca gözetmenler içindir.")

    # 🟡 TÜM sınavlar (onaylı + taslak) listelenecek
    atamalar = (
        GozetmenAtama.objects
        .filter(gozetmen=request.user)
        .select_related('sinav__ders', 'sinav__derslik')
        .order_by('sinav__tarih', 'sinav__saat')
    )

    # 🧠 Sadece onaylı sınavlar için not alabilsin
    onayli_sinav_ids = [a.sinav.id for a in atamalar if a.sinav.approved]

    existing_notes = ExamNote.objects.filter(
        gozetmen=request.user,
        sinav_id__in=onayli_sinav_ids
    )
    notes_map = { note.sinav_id: note for note in existing_notes }

    if request.method == 'POST':
        sinav_id = int(request.POST.get('sinav_id'))

        # ✅ Not girişi yalnızca onaylı sınavlara izin verilsin
        if sinav_id not in onayli_sinav_ids:
            messages.error(request, "Bu sınav henüz onaylanmadı. Not girilemez.")
            return redirect('gozetmen_sinav_programi')

        if 'delete_note' in request.POST:
            ExamNote.objects.filter(
                gozetmen=request.user,
                sinav_id=sinav_id
            ).delete()
            messages.success(request, "Notunuz silindi.")
            return redirect('gozetmen_sinav_programi')

        note_instance = notes_map.get(sinav_id)
        form = ExamNoteForm(request.POST, instance=note_instance)
        if form.is_valid():
            note = form.save(commit=False)
            note.gozetmen = request.user
            note.sinav_id = sinav_id
            note.save()
            messages.success(request, "Notunuz kaydedildi.")
            return redirect('gozetmen_sinav_programi')
        else:
            messages.error(request, "Not kaydedilirken bir hata oluştu.")
            return redirect('gozetmen_sinav_programi')

    for a in atamalar:
        a.note = notes_map.get(a.sinav.id)

    form = ExamNoteForm()

    return render(request, 'sinav_programi/gozetmen_programi.html', {
        'atamalar': atamalar,
        'form': form,
    })
# sinav_programi/views.py

import os
from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.shortcuts import render


# sinav_programi/views.py

from django.shortcuts import render
from django.conf import settings

# sinav_programi/views.py

import os
from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.shortcuts import render

# sinav_programi/views.py

import os
from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.shortcuts import render

# sinav_programi/views.py
import os
from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

@login_required
def oturma_planlari_list(request):
    plans_dir = os.path.join(settings.MEDIA_ROOT, 'oturma_planlari')

    # 🗑️ Silme isteği geldi mi bakalım
    if request.method == 'POST' and 'file_name' in request.POST:
        fname = request.POST['file_name']
        path = os.path.join(plans_dir, fname)
        if os.path.exists(path):
            try:
                os.remove(path)
                messages.success(request, f"“{fname}” silindi.")
            except Exception as e:
                messages.error(request, f"Silme sırasında hata: {e}")
        else:
            messages.error(request, f"Dosya bulunamadı: {fname}")
        return redirect('oturma_planlari')

    # Listeyi oluştur
    plans = []
    if os.path.isdir(plans_dir):
        for fname in sorted(os.listdir(plans_dir)):
            if fname.lower().endswith('.pdf'):
                plans.append({
                    'name': fname,
                    'url': f"{settings.MEDIA_URL}oturma_planlari/{fname}"
                })

    return render(request, 'sinav_programi/oturma_planlari_list.html', {
        'plans': plans
    })

from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect
from django.http import HttpResponseForbidden
from django.contrib import messages
from django.utils import timezone
from .models import Sinav

@login_required
def sinav_onay_toggle(request, pk):
    """
    Sınav onayı başkan tarafından yapılır veya geri alınır.
    """
    if request.user.role != 'baskan':
        return HttpResponseForbidden("Bu işlem yalnızca bölüm başkanı tarafından yapılabilir.")

    sinav = get_object_or_404(Sinav, pk=pk)

    if sinav.approved:
        sinav.approved = False
        sinav.approved_by = None
        sinav.approved_at = None
        messages.info(request, "Sınav onayı geri alındı.")
    else:
        sinav.approved = True
        sinav.approved_by = request.user
        sinav.approved_at = timezone.now()
        messages.success(request, "Sınav başarıyla onaylandı.")

    sinav.save()
    return redirect(request.META.get("HTTP_REFERER", "tarih_belirle"))
