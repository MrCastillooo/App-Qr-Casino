
from django import forms
from .models import Pozo

class PozoForm(forms.ModelForm):
    class Meta:
        model = Pozo
        fields = ['n_pozo', 'modelo', 'nombre', 'maquinas', 'base', 'tope']
        
        widgets = {
            # type="number" para "solo numero"
            'n_pozo': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Ej: 18003'}),
            
            # type="text" para "solo palabras" (es el default)
            'modelo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: IGT'}),
            
            # type="text" para "numeros y letras"
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: LINK ME'}),
            
            # Textarea para "numeros e simbolos especiales"
            'maquinas': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Ej: 180141/180156'}),
            
            # type="number" y 'step' para permitir decimales ("la coma solo si lo coloco yo")
            'base': forms.NumberInput(attrs={'class': 'form-control', 'type': 'number', 'step': '0.01', 'placeholder': 'Ej: 10000000'}),
            'tope': forms.NumberInput(attrs={'class': 'form-control', 'type': 'number', 'step': '0.01', 'placeholder': 'Ej: 6200000'}),
        }