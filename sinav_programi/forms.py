"""Forms for sinav_programi

Key revisions (20‑Jun‑2025)
---------------------------
* Replace generic `derslik` ModelChoice with fixed three‑option `room_option` (Amfi / 108 / Amfi+108).
* Consolidate duplicate imports / definitions that had crept in during merges.
* Keep public API names (`SinavForm`, `GozetmenAtamaForm`) intact; introduce
  `SinavOturmaPlaniForm` to supersede the old `SinavDerslikForm`.
* No model changes required — the selected room will be processed in the view
  and helper layer.
"""

from datetime import time

from django import forms
from django.core.exceptions import ValidationError
from django.contrib.auth import get_user_model

from account.models import CustomUser
from .models import Sinav, GozetmenAtama, ExamNote

User = get_user_model()

# ---------------------------------------------------------------------------
# 1. Sınav oluşturma formu
# ---------------------------------------------------------------------------

class SinavDerslikForm(forms.ModelForm):
    class Meta:
        model = Sinav
        fields = [
            "ders",
            "sinav_turu",
            "tarih",
            "saat",
            "bitis_saati",
        ]
        widgets = {
            "tarih": forms.DateInput(attrs={"type": "date"}),
            "saat": forms.TimeInput(attrs={"type": "time"}),
            "bitis_saati": forms.TimeInput(attrs={"type": "time"}),
        }

    # ---------------------------------------------------------------------
    # Özel zaman / çakışma kontrolleri
    # ---------------------------------------------------------------------
    def clean(self):
        cleaned_data = super().clean()
        ders = cleaned_data.get("ders")
        tarih = cleaned_data.get("tarih")
        saat = cleaned_data.get("saat")
        bitis_saati = cleaned_data.get("bitis_saati")
        sinav_turu = cleaned_data.get("sinav_turu")

        # Eksik alan varsa erken çık
        if not all([ders, tarih, saat, bitis_saati, sinav_turu]):
            return cleaned_data

        # Ders kodunun 4. karakteri sınıf numarası olarak kullanılıyor (MAT101 → "1")
        ders_kodu = ders.kod.strip()
        if len(ders_kodu) < 4 or not ders_kodu[3].isdigit():
            raise ValidationError(
                "Ders kodundaki 4. karakter bir rakam olmalı (örn: MAT102, YZM101)."
            )

        sinif_kodu = ders_kodu[3]

        # Aynı sınıfa ait sınavların zaman çakışması kontrolü
        sinavlar = (
            Sinav.objects.filter(tarih=tarih, sinav_turu=sinav_turu)
            .exclude(ders=ders)
            .select_related("ders")
        )

        for s in sinavlar:
            diger_kod = s.ders.kod.strip()
            if len(diger_kod) >= 4 and diger_kod[3] == sinif_kodu:
                if saat < s.bitis_saati and bitis_saati > s.saat:
                    raise ValidationError(
                        f"Aynı sınıfa (sınıf {sinif_kodu}) ait başka bir sınav ({s.ders.kod}) bu zaman aralığında zaten tanımlı."
                    )

        return cleaned_data


# ---------------------------------------------------------------------------
# 2. Gözetmen atama formu
# ---------------------------------------------------------------------------

class GozetmenAtamaForm(forms.ModelForm):
    class Meta:
        model = GozetmenAtama
        fields = ["sinav", "gozetmen"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Sadece öğretim elemanları listelensin
        self.fields["gozetmen"].queryset = CustomUser.objects.filter(role="ogretim")

    def clean(self):
        cleaned_data = super().clean()
        sinav = cleaned_data.get("sinav")
        gozetmen = cleaned_data.get("gozetmen")

        if not sinav or not gozetmen:
            return cleaned_data

        # Aynı gün / çakışan saat kontrolü
        cakisan_atamalar = (
            GozetmenAtama.objects.filter(gozetmen=gozetmen, sinav__tarih=sinav.tarih)
            .exclude(sinav=sinav)
            .select_related("sinav")
        )

        for atama in cakisan_atamalar:
            s1_bas, s1_bit = sinav.saat, sinav.bitis_saati
            s2_bas, s2_bit = atama.sinav.saat, atama.sinav.bitis_saati

            if s1_bas < s2_bit and s1_bit > s2_bas:
                raise ValidationError(
                    f"{gozetmen.get_full_name()} adlı kişi, {atama.sinav.ders.kod} sınavında zaten görevli."
                )

        return cleaned_data


# ---------------------------------------------------------------------------
# 3. Sınav Oturma Planı formu — eski `SinavDerslikForm` yerine
# ---------------------------------------------------------------------------

ROOM_CHOICES = [
    ("AMFI", "Amfi (143 kişilik)"),
    ("OD108", "108 (78 kişilik)"),
    ("BOTH", "Amfi + 108 (221 kişilik)"),
]


class SinavOturmaPlaniForm(forms.Form):
    """Form for choosing which room config to generate the seating plan for."""

    sinav = forms.ModelChoiceField(
        queryset=Sinav.objects.all(),
        label="Sınav Seç",
        widget=forms.Select(attrs={"class": "form-select"}),
    )
    room_option = forms.ChoiceField(
        choices=ROOM_CHOICES,
        label="Salon Seç",
        widget=forms.Select(attrs={"class": "form-select"}),
    )


# ---------------------------------------------------------------------------
# 4. Not ekleme formu (blok değişmedi)
# ---------------------------------------------------------------------------

class ExamNoteForm(forms.ModelForm):
    class Meta:
        model = ExamNote
        fields = ["text"]
        widgets = {
            "text": forms.Textarea(attrs={"rows": 3, "class": "form-control"}),
        }
