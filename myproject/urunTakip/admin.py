from django.contrib import admin
from .models import Kullanici, Urun, Kategori, IletisimMesaji

admin.site.register(Urun)
admin.site.register(Kategori)
admin.site.register(Kullanici)
admin.site.register(IletisimMesaji)
