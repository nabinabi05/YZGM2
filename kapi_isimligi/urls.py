from django.urls import path
from . import views

# kapi_isimligi/urls.py
app_name = 'kapi_isimligi'
urlpatterns = [
    path('',   views.isimlik_index, name='index'),
    path('<int:ogretim_elemani_id>/', views.isimlik, name='isimlik'),
]
