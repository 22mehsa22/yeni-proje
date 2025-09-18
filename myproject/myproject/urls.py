from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('urunTakip.urls')),  # urunTakip uygulamanızın url'leri dahil ediliyor
]
