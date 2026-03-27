from django.db import models
from ders_programi.models import Ders
from django.conf import settings
from ders_programi.models import Derslik
from django.utils import timezone

class Sinav(models.Model):
    SINAV_TURLERI = [
        ('vize', 'Vize'),
        ('final', 'Final'),
    ]

    ders = models.ForeignKey(Ders, on_delete=models.CASCADE)
    sinav_turu = models.CharField(max_length=10, choices=SINAV_TURLERI, null=False, blank=False)
    tarih = models.DateField(null=False, blank=False)
    saat = models.TimeField(null=False, blank=False)
    bitis_saati = models.TimeField(null=False, blank=False)
    derslik = models.ForeignKey(Derslik, on_delete=models.SET_NULL, null=True, blank=True)

    # Onay alanları
    approved = models.BooleanField(default=False)
    approved_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True, blank=True,
        on_delete=models.SET_NULL,
        related_name='approved_sinavlar'
    )
    approved_at = models.DateTimeField(null=True, blank=True)

    def approve(self, user):
        self.approved = True
        self.approved_by = user
        self.approved_at = timezone.now()
        self.save()

    def __str__(self):
        return f"{self.ders.ad} - {self.get_sinav_turu_display()}"


class GozetmenAtama(models.Model):
    sinav = models.ForeignKey(Sinav, on_delete=models.CASCADE)
    gozetmen = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('sinav', 'gozetmen')

    def __str__(self):
        return f"{self.sinav} - {self.gozetmen.username}"


class ExamNote(models.Model):
    sinav = models.ForeignKey(
        'Sinav',
        on_delete=models.CASCADE,
        related_name='notes'
    )
    gozetmen = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='exam_notes'
    )
    text = models.TextField('Notunuz', blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('sinav', 'gozetmen')
        verbose_name = 'Sınav Notu'
        verbose_name_plural = 'Sınav Notları'

    def __str__(self):
        return f"{self.sinav} – {self.gozetmen.get_full_name()}"