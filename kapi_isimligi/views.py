# kapi_isimligi/views.py

import io
import base64
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, HttpResponseForbidden
from django.template.loader import render_to_string
from xhtml2pdf import pisa

from account.models import CustomUser
from ders_programi.models import OgretimAtama, DersZamani, DerslikAtama

@login_required
def isimlik_index(request):
    # Öğretim elemanıysa direk kendi sayfasına
    if request.user.role == 'ogretim':
        return redirect("kapi_isimligi:isimlik", ogretim_elemani_id=request.user.id)

    # Başkan/Sekreter seçsin
    if request.user.role not in ['baskan', 'sekreter']:
        return HttpResponseForbidden("Yetkisiz erişim.")
    ogretim_list = CustomUser.objects.filter(role='ogretim')\
                                      .order_by('last_name','first_name')
    if request.method == "POST":
        oid = request.POST.get("ogretim_elemani")
        return redirect("kapi_isimligi:isimlik", ogretim_elemani_id=oid)

    return render(request, "kapi_isimligi/index.html", {
        "ogretim_list": ogretim_list
    })


@login_required
def isimlik(request, ogretim_elemani_id):
    # Yetki kontrolü
    if request.user.role in ['baskan','sekreter'] or request.user.id == ogretim_elemani_id:
        og = get_object_or_404(CustomUser, id=ogretim_elemani_id, role='ogretim')
    else:
        return HttpResponseForbidden("Yetkisiz erişim.")

    # Program verilerini hazırla
    atamalar = OgretimAtama.objects.filter(ogretim_elemani=og).select_related('ders')
    program = []
    for at in atamalar:
        ders       = at.ders
        zamanlar   = DersZamani.objects.filter(ders=ders)\
                                        .order_by('gun','baslangic_saat')
        derslikler = DerslikAtama.objects.filter(ders_zamani__in=zamanlar)\
                                         .select_related('derslik','ders_zamani')
        program.append({
            "ders": ders,
            "zamanlar": zamanlar,
            "derslikler": derslikler
        })

    context = {
        "ogretim": og,
        "program": program
    }

    # — PDF İSTEME —
    if request.GET.get("export") == "pdf":
        html = render_to_string("kapi_isimligi/kapi_isimligi.html", context)
        response = HttpResponse(content_type="application/pdf")
        response["Content-Disposition"] = (
            f'attachment; filename="{og.get_full_name()}_isimlik.pdf"'
        )
        pisa.CreatePDF(html, dest=response)
        return response

    # — HTML GÖRÜNTÜLEME —
    # Öğretim elemanı için html2canvas yakalama-templateli sayfa:
    if request.user.role == 'ogretim':
        return render(request,
                      "kapi_isimligi/kapi_isimligi_capture.html",
                      context)

    # Başkan/sekreter için klasik tablo
    return render(request,
                  "kapi_isimligi/kapi_isimligi.html",
                  context)
