
from django import forms
from .models import Funcionario


class FuncionarioForm(forms.ModelForm):
    class Meta:
        model = Funcionario
        fields = [
            'nome',
            'cpf',
            'telefone',
            'email',
            'cargo',
            'data_admissao',
            'ativo',
        ]

        labels = {
            'nome': 'Nome completo',
            'cpf': 'CPF',
            'telefone': 'Telefone',
            'email': 'E-mail',
            'cargo': 'Cargo',
            'data_admissao': 'Data de admissão',
            'ativo': 'Funcionário ativo',
        }

        widgets = {
            'data_admissao': forms.DateInput(attrs={
                'type': 'date'
            }),
        }
