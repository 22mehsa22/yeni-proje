from django.urls import path
from . import views

urlpatterns = [
    path('', views.giris_yap, name='index'),  # Burada name='index' yaptık
    path('urun/<int:urun_id>/begeni_toggle/', views.urun_begeni_toggle, name='urun_begeni_toggle'),

    path('kayit-ol/', views.kayit_ol, name='kayit_ol'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('kullanicilar/', views.kullanici_listesi, name='kullanici_listesi'),
    path('urunler/', views.urun_listesi, name='urun_listesi'),
    path('kategoriler/', views.kategori_listesi, name='kategori_listesi'),
    path('urun-sil/<int:urun_id>/', views.urun_sil, name='urun_sil'),
    path('urun-guncelle/<int:urun_id>/', views.urun_guncelle, name='urun_guncelle'),
    path('urun-ekle/', views.urun_ekle, name='urun_ekle'),
    path('urun-arama/', views.urun_arama, name='urun_arama'),
    path('urun-detay/<int:urun_id>/', views.urun_detay, name='urun_detay'),
    path('iletisim/', views.iletisim, name='iletisim'),
    path('iletisim-tesekkur/', views.iletisim_tesekkur, name='iletisim_tesekkur'),
    path('cikis/', views.cikis_yap, name='cikis_yap'),
    path('kayit/', views.kayit, name='kayit'),
]
