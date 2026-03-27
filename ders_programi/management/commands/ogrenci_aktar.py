# sinav_programi/excel_sync.py

import os
import django
import pandas as pd
from django.conf import settings
from django.db import transaction
from ders_programi.models import Student, Ders, OgrenciDers

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'yzgm2Proje.settings')
django.setup()

def sync_ogrenciders_from_excel():
    EXCEL_PATH = os.path.join(settings.BASE_DIR, "data", "ogrenci_listesi_yzm.xlsx")
    if not os.path.exists(EXCEL_PATH):
        return "Excel dosyası bulunamadı."

    df = pd.read_excel(EXCEL_PATH).fillna({'ogrenci_no': '', 'ders_kodu': '', 'ad': '', 'soyad': ''})

    skipped = []

    with transaction.atomic():
        OgrenciDers.objects.all().delete()

        for idx, row in df.iterrows():
            try:
                ogr_no = str(int(float(row['ogrenci_no']))).strip()
                ders_kod = str(row['ders_kodu']).strip()
                ad = str(row['ad']).strip()
                soyad = str(row['soyad']).strip()
            except Exception:
                skipped.append(idx + 2)
                continue

            if not ogr_no or not ders_kod:
                skipped.append(idx + 2)
                continue

            # Öğrenci yoksa oluştur
            student, _ = Student.objects.get_or_create(
                ogrenci_no=ogr_no,
                defaults={'ad': ad or 'Bilinmiyor', 'soyad': soyad or 'Bilinmiyor'}
            )

            try:
                ders = Ders.objects.get(kod=ders_kod)
                OgrenciDers.objects.get_or_create(ogrenci=student, ders=ders)
            except Ders.DoesNotExist:
                skipped.append(idx + 2)
                continue

    msg = f"{len(df) - len(skipped)} öğrenci eşleşti. {len(skipped)} satır atlandı."
    if skipped:
        msg += f" Atlanan satırlar: {skipped}"
    return msg

_all_ = ["sync_ogrenciders_from_excel"]