from django.conf import settings
from django.db import models
from django.utils import timezone


class Ders(models.Model):
    kod = models.CharField(max_length=10)
    ad = models.CharField(max_length=100)
    kredi = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.kod} - {self.ad}"


class Derslik(models.Model):
    ad = models.CharField(max_length=100)
    kapasite = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.ad} - {self.kapasite} kişi"


class DersZamani(models.Model):
    GUN_CHOICES = [
        ('Pzt', 'Pazartesi'),
        ('Sal', 'Salı'),
        ('Car', 'Çarşamba'),
        ('Per', 'Perşembe'),
        ('Cum', 'Cuma'),
    ]

    ders = models.ForeignKey('Ders', on_delete=models.CASCADE)
    gun = models.CharField(max_length=10, choices=GUN_CHOICES)
    baslangic_saat = models.TimeField()
    bitis_saat = models.TimeField()

    # ✅ Başkan onay alanları
    approved = models.BooleanField(default=False, verbose_name="Başkan Onaylı")
    approved_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="approved_ders_zamanlari",
    )
    approved_at = models.DateTimeField(null=True, blank=True)

    def approve(self, user):
        """Başkan onayladığında çağrılır."""
        self.approved = True
        self.approved_by = user
        self.approved_at = timezone.now()
        self.save()

    def __str__(self):
        return f"{self.ders.ad} - {self.gun} ({self.baslangic_saat} - {self.bitis_saat})"


class DerslikAtama(models.Model):
    ders_zamani = models.OneToOneField(DersZamani, on_delete=models.CASCADE)
    derslik = models.ForeignKey('Derslik', on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.ders_zamani} → {self.derslik}"


from account.models import CustomUser  # Öğretim elemanı modeli


class OgretimAtama(models.Model):
    ders = models.ForeignKey('Ders', on_delete=models.CASCADE)
    ogretim_elemani = models.ForeignKey(CustomUser, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.ders.ad} → {self.ogretim_elemani.get_full_name()}"


class Student(models.Model):
    ogrenci_no = models.CharField(max_length=20, unique=True)
    ad = models.CharField(max_length=100)
    soyad = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.ad} {self.soyad} ({self.ogrenci_no})"


class OgrenciDers(models.Model):
    ogrenci = models.ForeignKey('Student', on_delete=models.CASCADE)
    ders = models.ForeignKey('Ders', on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.ogrenci} → {self.ders}"


class ProgramNote(models.Model):
    ogretim_elemani = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='program_notes',
    )
    text = models.TextField('Notunuz', blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Program Notu'
        verbose_name_plural = 'Program Notları'
        unique_together = ('ogretim_elemani',)  # bir kişi için tek kayıt

    def __str__(self):
        return f"{self.ogretim_elemani.get_full_name()} – Not"
