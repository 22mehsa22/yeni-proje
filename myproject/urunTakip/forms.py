from django import forms
from .models import Urun

class UrunForm(forms.ModelForm):
    class Meta:
        model = Urun
        fields = ['ad', 'kategori', 'fiyat', 'stok']

class IletisimForm(forms.Form):
    isim = forms.CharField(
        max_length=100, 
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Adınız'})
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email adresiniz'})
    )
    mesaj = forms.CharField(
        widget=forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Mesajınız', 'rows': 5})
    )
