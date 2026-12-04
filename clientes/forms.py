
from django import forms
from .models import Cliente


class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = [
            'nome',
            'cpf',
            'telefone',
            'email',
            'endereco',
        ]

        labels = {
            'nome': 'Nome completo',
            'cpf': 'CPF',
            'telefone': 'Telefone',
            'email': 'E-mail',
            'endereco': 'Endereço',
        }

        widgets = {
            'nome': forms.TextInput(attrs={
                'placeholder': 'Digite o nome completo'
            }),
            'cpf': forms.TextInput(attrs={
                'placeholder': '000.000.000-00'
            }),
            'telefone': forms.TextInput(attrs={
                'placeholder': '(00) 00000-0000'
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'exemplo@email.com'
            }),
            'endereco': forms.Textarea(attrs={
                'placeholder': 'Digite o endereço completo',
                'rows': 3
            }),
        }
