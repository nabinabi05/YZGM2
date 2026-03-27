from django.urls import path
from . import views

urlpatterns = [
    path('ekle/', views.ders_ekle, name='ders_ekle'),
    path('sil/<int:pk>/', views.ders_sil, name='ders_sil'),
    path('derslik-olustur/', views.derslik_olustur, name='derslik_olustur'),
    path('derslik-sil/<int:pk>/', views.derslik_sil, name='derslik_sil'),
    path('ders-zaman-ata/',views.ders_zamani_ekle,name='ders_zamani_ekle'),
    path('ders-zamani-sil/<int:pk>/', views.ders_zamani_sil, name='ders_zamani_sil'),  # 👈 burası eklendi
    path('derslik-atama/', views.derslik_atama, name='derslik_atama'),
    path('derslik-atama/sil/<int:pk>/', views.derslik_atama_sil, name='derslik_atama_sil'),
    path('ogretim-atama/', views.ogretim_atama, name='ogretim_atama'),
    path('ogretim-atama/sil/<int:pk>/', views.ogretim_atama_sil, name='ogretim_atama_sil'),
    path('ogretim/ders-programi/', views.ogretim_ders_programi, name='ogretim_ders_programi'),
    path('derslik-uygunluk/', views.derslik_sec, name='derslik_sec'),
    path('sync-ogrenciders/', views.sync_ogrenciders_view, name='sync_ogrenciders'),
    path(
        'ogretim-program-gor/',
        views.ogretim_program_gor,
        name='ogretim_program_gor'
    ),
    path('notes/', views.note_list, name='note_list'),
    path('notes/program/delete/<int:pk>/', views.program_note_delete, name='program_note_delete'),
    path('notes/exam/delete/<int:pk>/', views.exam_note_delete, name='exam_note_delete'),
    path('ders-zamani/<int:pk>/onay/', views.ders_onay_toggle, name='ders_onay_toggle'),
]
