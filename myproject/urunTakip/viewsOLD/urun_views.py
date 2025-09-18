from django.shortcuts import render
from urunTakip.models import Urun

def urun_listesi(request):
    urunler = Urun.objects.all()
    return render(request, 'urunTakip/urun_listesi.html', {'urunler': urunler})
