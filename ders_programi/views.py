from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .forms import DersForm
from .models import Ders
from .models import Derslik
from .forms import DersZamaniForm
from .models import DersZamani
from .models import DerslikAtama
from .forms import DerslikAtamaForm
from django.contrib import messages
from .forms import OgretimAtamaForm
from .models import OgretimAtama

from django.db.models import Count

# ders_programi/views.py

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.db.models import Count

from .models import Ders
from .forms import DersForm

@login_required
def ders_ekle(request):
    # Yalnızca sekreter veya başkan girebilsin
    if request.user.role not in ['sekreter', 'baskan']:
        return HttpResponseForbidden("Bu sayfa sadece bölüm başkanı ve sekreter içindir.")

    # Dersler: her dersin yanında o dersi alan öğrenci sayısını alıyoruz
    dersler = Ders.objects.annotate(
        ogrenci_sayisi=Count('ogrenciders')
    )

    if request.method == 'POST':
        form = DersForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('ders_ekle')
    else:
        form = DersForm()

    return render(request, 'ders_programi/ders_ekle.html', {
        'form': form,
        'dersler': dersler,
    })


@login_required
def ders_sil(request, pk):
    if request.user.role not in ['sekreter', 'baskan']:
        return HttpResponseForbidden("Bu sayfa sadece bölüm başkanı ve sekreter içindir.")

    ders = get_object_or_404(Ders, pk=pk)
    ders.delete()
    return redirect('ders_ekle')

from .forms import DerslikForm

@login_required
def derslik_olustur(request):
    if request.user.role not in ['sekreter', 'baskan']:
        return HttpResponseForbidden("Bu sayfa sadece bölüm başkanı ve sekreter içindir.")

    if request.method == 'POST':
        form = DerslikForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('derslik_olustur')
    else:
        form = DerslikForm()

    derslikler = Derslik.objects.all()
    return render(request, 'ders_programi/derslik_olustur.html', {
        'form': form,
        'derslikler': derslikler
    })

@login_required
def derslik_sil(request, pk):
    if request.user.role not in ['sekreter', 'baskan']:
        return HttpResponseForbidden("Bu sayfa sadece bölüm başkanı ve sekreter içindir.")
    
    derslik = get_object_or_404(Derslik, pk=pk)
    derslik.delete()
    return redirect('derslik_olustur')  # URL adın buysa

@login_required
def ders_zamani_ekle(request):
    if request.user.role not in ['sekreter', 'baskan']:
        return HttpResponseForbidden("Bu sayfa sadece bölüm başkanı ve sekreter içindir.")
    
    if request.method == 'POST':
        form = DersZamaniForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('ders_zamani_ekle')
    else:
        form = DersZamaniForm()

    zamanlar = DersZamani.objects.all()
    return render(request, 'ders_programi/ders_zamani_ekle.html', {'form': form, 'zamanlar': zamanlar})

@login_required
def ders_zamani_sil(request, pk):
    ders_zamani = get_object_or_404(DersZamani, pk=pk)
    
    # Sadece sekreter silebilsin (isteğe bağlı)
    if request.user.role not in ['sekreter', 'baskan']:
        return HttpResponseForbidden("Bu sayfa sadece bölüm başkanı ve sekreter içindir.")

    ders_zamani.delete()
    return redirect('ders_zamani_ekle')  # veya ilgili view'in adı neyse


from django.contrib import messages

def derslik_atama(request):
    if request.user.role not in ['sekreter', 'baskan']:
        return HttpResponseForbidden("Bu sayfa sadece bölüm başkanı ve sekreter içindir.")

    atamalar = DerslikAtama.objects.select_related('ders_zamani', 'derslik')

    if request.method == 'POST':
        form = DerslikAtamaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Atama başarılı.")
            return redirect('derslik_atama')
        else:
            for field, error_list in form.errors.items():
                for error in error_list:
                    messages.error(request, f"{field.capitalize()}: {error}")
    else:
        form = DerslikAtamaForm()

    return render(request, 'ders_programi/derslik_atama.html', {
        'form': form,
        'atamalar': atamalar,
    })

def derslik_atama_sil(request, pk):
    if request.user.role not in ['sekreter', 'baskan']:
        return HttpResponseForbidden("Bu sayfa sadece bölüm başkanı ve sekreter içindir.")
    
    atama = get_object_or_404(DerslikAtama, pk=pk)
    atama.delete()
    messages.success(request, "Atama silindi.")
    return redirect('derslik_atama')

@login_required
def ogretim_atama(request):
    if request.user.role not in ['sekreter', 'baskan']:
        return HttpResponseForbidden("Bu işlem yalnızca yetkili kullanıcılar içindir.")

    if request.method == 'POST':
        form = OgretimAtamaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Ders ataması başarıyla yapıldı.")
            return redirect('ogretim_atama')
    else:
        form = OgretimAtamaForm()

    atamalar = OgretimAtama.objects.select_related('ders', 'ogretim_elemani')
    zamanlar = DersZamani.objects.select_related('ders')

    return render(request, 'ders_programi/ogretim_atama.html', {
        'form': form,
        'atamalar': atamalar,
        'zamanlar': zamanlar,  # 👈 eklendi
    })


@login_required
def ogretim_atama_sil(request, pk):
    if request.user.role not in ['sekreter', 'baskan']:
        return HttpResponseForbidden("Bu işlem yalnızca yetkili kullanıcılar içindir.")
    
    atama = get_object_or_404(OgretimAtama, pk=pk)
    atama.delete()
    messages.success(request, "Atama başarıyla silindi.")
    return redirect('ogretim_atama')




from .models import Derslik
from django.shortcuts import render, redirect
from datetime import time

@login_required
def derslik_sec(request):
    if request.user.role not in ['baskan', 'sekreter']:
        return HttpResponseForbidden("Bu sayfa sadece bölüm başkanı ve sekreter içindir.")

    derslikler = Derslik.objects.all()
    takvim = None
    secilen_derslik = None
    atama_doluluk_bilgileri = []

    if request.method == "POST":
        derslik_id = request.POST.get('derslik_id')
        if derslik_id:
            secilen_derslik = get_object_or_404(Derslik, pk=derslik_id)
            atamalar = DerslikAtama.objects.filter(derslik=secilen_derslik).select_related('ders_zamani__ders')

            # 🔹 Doluluk bilgisi hazırlanıyor
            for atama in atamalar:
                ders = atama.ders_zamani.ders
                ogrenci_sayisi = ders.ogrenciders_set.count()
                atama_doluluk_bilgileri.append({
                    'ders_adi': ders.ad,
                    'gun': atama.ders_zamani.gun,
                    'saat': f"{atama.ders_zamani.baslangic_saat.strftime('%H:%M')} - {atama.ders_zamani.bitis_saat.strftime('%H:%M')}",
                    'ogrenci_sayisi': ogrenci_sayisi,
                    'kapasite': secilen_derslik.kapasite
                })

            # 🔹 Takvim hesaplaması (boş saatler)
            GUNLER = ['Pzt', 'Sal', 'Car', 'Per', 'Cum']
            SAAT_BASLANGIC = time(8, 0)
            SAAT_BITIS = time(20, 0)

            def bos_zamanlar_hesapla(dolu_araliklar, baslangic, bitis):
                bos_araliklar = []
                onceki = baslangic
                for basla, bitir in sorted(dolu_araliklar):
                    if onceki < basla:
                        bos_araliklar.append((onceki, basla))
                    onceki = max(onceki, bitir)
                if onceki < bitis:
                    bos_araliklar.append((onceki, bitis))
                return bos_araliklar

            takvim = {}
            for gun in GUNLER:
                dolu_araliklar = [
                    (a.ders_zamani.baslangic_saat, a.ders_zamani.bitis_saat)
                    for a in atamalar if a.ders_zamani.gun == gun
                ]
                takvim[gun] = bos_zamanlar_hesapla(dolu_araliklar, SAAT_BASLANGIC, SAAT_BITIS)

    return render(request, 'ders_programi/derslik_uygunluk.html', {
        'derslikler': derslikler,
        'secilen_derslik': secilen_derslik,
        'takvim': takvim,
        'doluluklar': atama_doluluk_bilgileri  # 👈 eklendi
    })

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .models import OgretimAtama, DersZamani, DerslikAtama, ProgramNote
from .forms import ProgramNoteForm

# views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.contrib import messages

from .models import OgretimAtama, DersZamani, DerslikAtama, ProgramNote
from .forms import ProgramNoteForm

@login_required
def ogretim_ders_programi(request):
    if request.user.role != 'ogretim':
        return HttpResponseForbidden()

    atamalar = OgretimAtama.objects.filter(
        ogretim_elemani=request.user
    ).select_related('ders')

    program = []
    for at in atamalar:
        ders = at.ders
        zamanlar = DersZamani.objects.filter(
            ders=ders
        ).order_by('gun', 'baslangic_saat')  # ⬅️ tüm saatler geliyor (onaylı + taslak)
        derslikler = DerslikAtama.objects.filter(
            ders_zamani__in=zamanlar
        ).select_related('derslik','ders_zamani')
        program.append({
            'ders': ders,
            'zamanlar': zamanlar,
            'derslikler': derslikler
        })

    note, created = ProgramNote.objects.get_or_create(
        ogretim_elemani=request.user
    )

    if request.method == 'POST':
        if 'delete_note' in request.POST:
            note.delete()
            messages.success(request, "Notunuz silindi.")
            return redirect('ogretim_ders_programi')
        else:
            form = ProgramNoteForm(request.POST, instance=note)
            if form.is_valid():
                form.save()
                messages.success(request, "Notunuz kaydedildi.")
                return redirect('ogretim_ders_programi')
    else:
        form = ProgramNoteForm(instance=note)

    return render(request, 'ders_programi/ogretimgDersleriGor.html', {
        'program': program,
        'form': form,
        'note': note,
    })

from .excel_sync import sync_ogrenciders_from_excel
@login_required
def sync_ogrenciders_view(request):
    # Sadece sekreter veya başkan
    if request.user.role not in ['sekreter', 'baskan']:
        return HttpResponseForbidden("Yetkisiz erişim.")
    # senkronize et ve mesajı al
    result_msg = sync_ogrenciders_from_excel()
    
    # sizi uygun bir sayfaya yönlendir
    return redirect('ders_ekle')




# ders_programi/views.py

from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from account.models import CustomUser
from .models import OgretimAtama, DersZamani, DerslikAtama

@login_required
def ogretim_program_gor(request):
    # sadece sekreter veya başkan görebilsin
    if request.user.role not in ['sekreter', 'baskan']:
        return HttpResponseForbidden("Yetkisiz erişim.")

    # bütün öğretim elemanları
    ogretim_list = CustomUser.objects.filter(role='ogretim').order_by('last_name','first_name')

    selected = None
    program = None

    if request.method == 'POST':
        oid = request.POST.get('ogretim_elemani')
        if oid:
            selected = get_object_or_404(CustomUser, id=oid, role='ogretim')

            # atamaları al
            atamalar = OgretimAtama.objects.filter(
                ogretim_elemani=selected
            ).select_related('ders').order_by('ders__kod')

            # her ders için zaman ve derslik bilgisi
            program = []
            for at in atamalar:
                ders = at.ders
                zamanlar = DersZamani.objects.filter(
                    ders=ders
                ).order_by('gun','baslangic_saat')
                derslikler = DerslikAtama.objects.filter(
                    ders_zamani__in=zamanlar
                ).select_related('derslik','ders_zamani')
                program.append({
                    'ders': ders,
                    'zamanlar': zamanlar,
                    'derslikler': derslikler
                })

    return render(request, 'ders_programi/ogretim_program_gor.html', {
        'ogretim_list': ogretim_list,
        'selected':     selected,
        'program':      program,
    })
# ders_programi/views.py
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.contrib import messages

from .models import ProgramNote

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.contrib import messages

from .models import ProgramNote

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.contrib import messages

from .models import ProgramNote
from sinav_programi.models import ExamNote

@login_required
def note_list(request):
    # Yalnızca başkan ve sekreter
    if request.user.role not in ['baskan', 'sekreter']:
        return HttpResponseForbidden("Bu sayfa sadece başkan ve sekreter içindir.")

    program_notes = ProgramNote.objects.select_related('ogretim_elemani').all()
    exam_notes    = ExamNote.objects.select_related('gozetmen', 'sinav__ders').all()

    return render(request, 'ders_programi/note_list.html', {
        'program_notes': program_notes,
        'exam_notes': exam_notes,
    })

@login_required
def program_note_delete(request, pk):
    if request.user.role not in ['baskan', 'sekreter']:
        return HttpResponseForbidden()
    note = get_object_or_404(ProgramNote, pk=pk)
    note.delete()
    messages.success(request, "Ders programı notu silindi.")
    return redirect('note_list')

@login_required
def exam_note_delete(request, pk):
    if request.user.role not in ['baskan', 'sekreter']:
        return HttpResponseForbidden()
    note = get_object_or_404(ExamNote, pk=pk)
    note.delete()
    messages.success(request, "Sınav programı notu silindi.")
    return redirect('ders_programi:note_list')


# — views.py —
from django.shortcuts import render, redirect, get_object_or_404
from django.http     import HttpResponseForbidden
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils    import timezone

from .models  import (Ders, Derslik, DersZamani, DerslikAtama,
                      OgretimAtama, ProgramNote)
# … varsa başka modeller …

# ⬇️  YENİ  —  başkan onay / geri-al düğmesi
@login_required
def ders_onay_toggle(request, pk):
    """Bölüm başkanı ders satırını onaylar veya onayı geri alır."""
    if request.user.role != 'baskan':
        return HttpResponseForbidden("Sadece bölüm başkanı onay verebilir.")

    dz = get_object_or_404(DersZamani, pk=pk)

    if dz.approved:             # onaylıysa geri al
        dz.approved     = False
        dz.approved_by  = None
        dz.approved_at  = None
        messages.info(request, "Onay geri alındı.")
    else:                       # taslaksa onayla
        dz.approved     = True
        dz.approved_by  = request.user
        dz.approved_at  = timezone.now()
        messages.success(request, "Ders zamanı onaylandı.")

    dz.save()
    # geldiği sayfaya geri dön; referer yoksa ders listesine
    return redirect(request.META.get("HTTP_REFERER", "ders_zamani_ekle"))
