
from django import forms
from .models import Veiculo


class VeiculoForm(forms.ModelForm):
    class Meta:
        model = Veiculo
        fields = [
            'cliente',
            'marca',
            'modelo',
            'ano',
            'placa',
            'cor',
            'quilometragem',
        ]

        labels = {
            'cliente': 'Proprietário',
            'marca': 'Marca',
            'modelo': 'Modelo',
            'ano': 'Ano',
            'placa': 'Placa',
            'cor': 'Cor',
            'quilometragem': 'Quilometragem',
        }

        widgets = {
            'ano': forms.NumberInput(attrs={'min': 1900}),
            'quilometragem': forms.NumberInput(attrs={'min': 0}),
        }
