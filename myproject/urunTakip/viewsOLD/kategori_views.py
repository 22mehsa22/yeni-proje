from django.shortcuts import render
from urunTakip.models import Kategori

def kategori_listesi(request):
    kategoriler = Kategori.objects.all()
    return render(request, 'urunTakip/kategori_listesi.html', {'kategoriler': kategoriler})
