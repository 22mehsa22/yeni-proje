from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth.forms import UserCreationForm

from .models import Kullanici, Urun, Kategori, IletisimMesaji, Siparis, SiparisDetay, Begeni  # Begeni modelini ekledik
from .forms import UrunForm, IletisimForm

# Giriş yapma sayfası - index olarak tanımlanmış
def index(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        sifre = request.POST.get('sifre')

        if not email or not sifre:
            messages.error(request, 'Lütfen email ve şifreyi giriniz.')
            return render(request, 'urunTakip/index.html')

        try:
            kullanici = Kullanici.objects.get(email=email)
            if kullanici.sifre == sifre:
                request.session['kullanici_id'] = kullanici.id
                return redirect('dashboard')
            else:
                messages.error(request, 'Şifre hatalı.')
        except Kullanici.DoesNotExist:
            messages.error(request, 'Kullanıcı bulunamadı.')

    return render(request, 'urunTakip/index.html')

# Kayıt ol sayfası
def kayit_ol(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        ad = request.POST.get('ad')
        sifre = request.POST.get('sifre')

        if not email or not ad or not sifre:
            messages.error(request, 'Lütfen tüm alanları eksiksiz doldurun.')
            return render(request, 'urunTakip/kayit.html')

        if Kullanici.objects.filter(email=email).exists():
            messages.error(request, 'Bu email zaten kayıtlı.')
            return render(request, 'urunTakip/kayit.html')

        Kullanici.objects.create(email=email, ad=ad, sifre=sifre)
        messages.success(request, 'Kayıt başarılı, giriş yapabilirsiniz.')
        return redirect('index')

    return render(request, 'urunTakip/kayit.html')

# Dashboard - giriş yapmış kullanıcılar için
def dashboard(request):
    kullanici_id = request.session.get('kullanici_id')
    if not kullanici_id:
        return redirect('index')

    kullanici = get_object_or_404(Kullanici, id=kullanici_id)
    return render(request, 'urunTakip/dashboard.html', {'kullanici': kullanici})

# Kullanıcı listesi
def kullanici_listesi(request):
    kullanicilar = Kullanici.objects.all()
    return render(request, 'urunTakip/kullanici_listesi.html', {'kullanicilar': kullanicilar})

# Ürün listesi
def urun_listesi(request):
    query = request.GET.get('q', '')
    if query:
        urunler = Urun.objects.filter(ad__icontains=query)
    else:
        urunler = Urun.objects.all()
    return render(request, 'urunTakip/urun_listesi.html', {'urunler': urunler, 'query': query})

# Kategori listesi
def kategori_listesi(request):
    kategoriler = Kategori.objects.all()
    return render(request, 'urunTakip/kategori_listesi.html', {'kategoriler': kategoriler})

# Ürün silme (Admin kontrolü ile)
@user_passes_test(lambda u: u.is_staff)
def urun_sil(request, urun_id):
    urun = get_object_or_404(Urun, id=urun_id)
    urun.delete()
    messages.success(request, "Ürün başarıyla silindi.")
    return redirect('urun_listesi')

# Ürün güncelleme (Admin kontrolü ile)
@user_passes_test(lambda u: u.is_staff)
def urun_guncelle(request, urun_id):
    urun = get_object_or_404(Urun, id=urun_id)
    if request.method == 'POST':
        form = UrunForm(request.POST, instance=urun)
        if form.is_valid():
            form.save()
            messages.success(request, "Ürün başarıyla güncellendi.")
            return redirect('urun_listesi')
    else:
        form = UrunForm(instance=urun)
    return render(request, 'urunTakip/urun_guncelle.html', {'form': form})

# Ürün ekleme
def urun_ekle(request):
    if request.method == 'POST':
        form = UrunForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Ürün başarıyla eklendi.")
            return redirect('urun_listesi')
    else:
        form = UrunForm()
    return render(request, 'urunTakip/urun_ekle.html', {'form': form})

# Ürün arama (liste sayfasında olabilir)
def urun_arama(request):
    query = request.GET.get('q', '')
    if query:
        urunler = Urun.objects.filter(ad__icontains=query)
    else:
        urunler = Urun.objects.all()
    return render(request, 'urunTakip/urun_arama.html', {'urunler': urunler, 'query': query})

# Ürün detay sayfası
def urun_detay(request, urun_id):
    urun = get_object_or_404(Urun, id=urun_id)
    return render(request, 'urunTakip/urun_detay.html', {'urun': urun})

# İletişim formu
def iletisim(request):
    if request.method == "POST":
        form = IletisimForm(request.POST)
        if form.is_valid():
            isim = form.cleaned_data['isim']
            email = form.cleaned_data['email']
            mesaj = form.cleaned_data['mesaj']

            IletisimMesaji.objects.create(isim=isim, email=email, mesaj=mesaj)

            konu = f"{isim} adlı kullanıcıdan iletişim mesajı"
            icerik = f"Gönderen: {isim}\nEmail: {email}\n\nMesaj:\n{mesaj}"

            try:
                send_mail(
                    konu,
                    icerik,
                    settings.DEFAULT_FROM_EMAIL,
                    [settings.DEFAULT_FROM_EMAIL],
                    fail_silently=False,
                )
            except Exception as e:
                messages.error(request, "Mesaj gönderilirken hata oluştu, lütfen daha sonra tekrar deneyin.")
                print(f"Mail gönderme hatası: {e}")
                return redirect('iletisim')

            messages.success(request, "Mesajınız için teşekkür ederiz.")
            return redirect('iletisim_tesekkur')
    else:
        form = IletisimForm()

    return render(request, 'urunTakip/iletisim.html', {'form': form})

# İletişim teşekkür sayfası
def iletisim_tesekkur(request):
    return render(request, 'urunTakip/iletisim_tesekkur.html')

# Çıkış yapma (session temizleme)
def cikis_yap(request):
    if request.method == 'POST':
        request.session.pop('kullanici_id', None)
    return redirect('index')

# Django'nun kendi kullanıcı kayıt formunu kullanma (opsiyonel)
def kayit(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('giris_yap')  # Kayıt sonrası giriş sayfasına yönlendir
    else:
        form = UserCreationForm()
    return render(request, 'urunTakip/kayit.html', {'form': form})

# giris_yap fonksiyonu index fonksiyonunun alias'ı
giris_yap = index

# Satın alma işlemi
def satin_al(request, urun_id):
    if request.method == 'POST':
        kullanici_id = request.session.get('kullanici_id')
        if not kullanici_id:
            messages.error(request, "Lütfen satın alma işlemi için giriş yapınız.")
            return redirect('index')

        urun = get_object_or_404(Urun, id=urun_id)
        if urun.stok <= 0:
            messages.error(request, "Ürün stokta kalmamıştır.")
            return redirect('urun_detay', urun_id=urun_id)

        kullanici = get_object_or_404(Kullanici, id=kullanici_id)
        siparis, _ = Siparis.objects.get_or_create(kullanici=kullanici, tamamlandi=False)

        siparis_detay, olusturuldu = SiparisDetay.objects.get_or_create(siparis=siparis, urun=urun)
        if not olusturuldu:
            siparis_detay.adet += 1
        siparis_detay.save()

        urun.stok -= 1
        urun.save()

        messages.success(request, f"{urun.ad} ürünü başarıyla satın alındı.")
        return redirect('siparis_takip')

    return redirect('urun_detay', urun_id=urun_id)

# 🔽🔽🔽 Beğenme toggle fonksiyonu 🔽🔽🔽
def urun_begeni_toggle(request, urun_id):
    kullanici_id = request.session.get('kullanici_id')
    if not kullanici_id:
        messages.error(request, "Beğenmek için giriş yapmalısınız.")
        return redirect('index')

    kullanici = get_object_or_404(Kullanici, id=kullanici_id)
    urun = get_object_or_404(Urun, id=urun_id)

    mevcut_begeni = Begeni.objects.filter(kullanici=kullanici, urun=urun)

    if mevcut_begeni.exists():
        mevcut_begeni.delete()  # Beğeniyi kaldır
        messages.success(request, f"{urun.ad} ürünündeki beğeniniz kaldırıldı.")
    else:
        Begeni.objects.create(kullanici=kullanici, urun=urun)  # Beğeniyi ekle
        messages.success(request, f"{urun.ad} ürünü beğenildi.")

    return redirect('urun_detay', urun_id=urun.id)
def urun_detay(request, urun_id):
    urun = get_object_or_404(Urun, id=urun_id)
    kullanici_id = request.session.get('kullanici_id')
    user_been_liked = False

    if kullanici_id:
        kullanici = get_object_or_404(Kullanici, id=kullanici_id)
        user_been_liked = Begeni.objects.filter(kullanici=kullanici, urun=urun).exists()

    return render(request, 'urunTakip/urun_detay.html', {
        'urun': urun,
        'user_been_liked': user_been_liked,
    })
from django.http import JsonResponse
from django.shortcuts import get_object_or_404

def ajax_begeni_toggle(request):
    if request.method == 'POST':
        kullanici_id = request.session.get('kullanici_id')
        if not kullanici_id:
            return JsonResponse({'error': 'Giriş yapmalısınız.'}, status=403)

        urun_id = request.POST.get('urun_id')
        if not urun_id:
            return JsonResponse({'error': 'Ürün ID gönderilmedi.'}, status=400)

        kullanici = get_object_or_404(Kullanici, id=kullanici_id)
        urun = get_object_or_404(Urun, id=urun_id)

        mevcut_begeni = Begeni.objects.filter(kullanici=kullanici, urun=urun)

        if mevcut_begeni.exists():
            mevcut_begeni.delete()  # Beğeniyi kaldır
            begenildi = False
        else:
            Begeni.objects.create(kullanici=kullanici, urun=urun)  # Beğeniyi ekle
            begenildi = True

        toplam_begeni = Begeni.objects.filter(urun=urun).count()

        return JsonResponse({'begenildi': begenildi, 'toplam_begeni': toplam_begeni})

    return JsonResponse({'error': 'Geçersiz istek.'}, status=400)
def urun_detay(request, urun_id):
    print("ÜRÜN DETAY SAYFASI ÇAĞRILDI")
    urun = get_object_or_404(Urun, id=urun_id)
    # ...
