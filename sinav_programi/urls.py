# sinav_programi/urls.py

from django.urls import path
from . import views



urlpatterns = [
    path('sinav-ekle/', views.sinav_ekle, name='tarih_belirle'),
    path('sinav-sil/<int:pk>/', views.sinav_sil, name='sinav_sil'),
    path('gozetmen-atama/', views.gozetmen_atama, name='gozetmen_atama'),
    path('gozetmen-sil/<int:pk>/', views.gozetmen_sil, name='gozetmen_sil'),
    path('oturma-plani/', views.sinav_oturma_plani, name='sinav_oturma_plani'),
    # sizin gözetmen programı view’ü için
    path('oturma-planlari/', views.oturma_planlari_list, name='oturma_planlari'),
    # öğretim elemanı sınav programı için
    path('ogretim/sinav-programi/', views.gozetmen_sinav_programi, name='gozetmen_sinav_programi'),
    path('sinav/<int:pk>/onayla/', views.sinav_onay_toggle, name='sinav_onay_toggle'),
]