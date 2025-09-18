from django.db import models

class Kullanici(models.Model):
    ad = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    sifre = models.CharField(max_length=100)  # Şifre alanı

    def __str__(self):
        return self.ad

class Kategori(models.Model):
    ad = models.CharField(max_length=100)

    def __str__(self):
        return self.ad

class Urun(models.Model):
    ad = models.CharField(max_length=100)
    fiyat = models.DecimalField(max_digits=10, decimal_places=2)
    stok = models.PositiveIntegerField(default=0)
    kategori = models.ForeignKey(Kategori, on_delete=models.CASCADE)

    def __str__(self):
        return self.ad

    def toplam_begeni(self):
        return self.begeni_set.count()

class IletisimMesaji(models.Model):
    isim = models.CharField(max_length=100)
    email = models.EmailField()
    mesaj = models.TextField()
    olusturulma_tarihi = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.isim} - {self.email}"

# Satın alma sistemi modelleri

class Siparis(models.Model):
    kullanici = models.ForeignKey(Kullanici, on_delete=models.CASCADE)
    tarih = models.DateTimeField(auto_now_add=True)
    tamamlandi = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.kullanici.ad} - {self.tarih.strftime('%Y-%m-%d %H:%M')}"

class SiparisDetay(models.Model):
    siparis = models.ForeignKey(Siparis, related_name='detaylar', on_delete=models.CASCADE)
    urun = models.ForeignKey(Urun, on_delete=models.CASCADE)
    adet = models.PositiveIntegerField(default=1)

    def toplam_fiyat(self):
        return self.adet * self.urun.fiyat

    def __str__(self):
        return f"{self.urun.ad} x {self.adet}"

# Beğenme (Like) modeli

class Begeni(models.Model):
    kullanici = models.ForeignKey(Kullanici, on_delete=models.CASCADE)
    urun = models.ForeignKey(Urun, on_delete=models.CASCADE)
    tarih = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('kullanici', 'urun')  # Aynı kullanıcı aynı ürünü sadece 1 kere beğenebilir

    def __str__(self):
        return f"{self.kullanici.ad} -> {self.urun.ad}"
