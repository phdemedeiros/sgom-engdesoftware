
from django import forms
from .models import Servico

class ServicoForm(forms.ModelForm):
    class Meta:
        model = Servico
        fields = [
            'nome',
            'descricao',
            'preco',
            'tempo_estimado',
            'ativo',
        ]

        labels = {
            'nome': 'Nome do serviço',
            'descricao': 'Descrição',
            'preco': 'Preço (R$)',
            'tempo_estimado': 'Tempo estimado (minutos)',
            'ativo': 'Serviço ativo',
        }

        widgets = {
            'preco': forms.NumberInput(attrs={
                'step': '0.01',
                'min': '0'
            }),
            'tempo_estimado': forms.NumberInput(attrs={
                'min': '1'
            }),
            'descricao': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'Descreva o serviço oferecido'
            }),
        }