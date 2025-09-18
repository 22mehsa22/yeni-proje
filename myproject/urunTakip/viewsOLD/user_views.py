from django.shortcuts import render
from urunTakip.models import Kullanici

def kullanici_listesi(request):
    kullanicilar = Kullanici.objects.all()
    return render(request, 'urunTakip/kullanici_listesi.html', {'kullanicilar': kullanicilar})
