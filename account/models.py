
from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    ROLE_CHOICES = [
        ('baskan', 'Bölüm Başkanı'),
        ('sekreter', 'Bölüm Sekreteri'),
        ('ogretim', 'Öğretim Elemanı'),
    ]

    role = models.CharField(max_length=20, choices=ROLE_CHOICES, blank=True, null=True)


    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"

