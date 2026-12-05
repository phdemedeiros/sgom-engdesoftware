
from django import forms
from django.forms import inlineformset_factory

from .models import OrdemServico, ItemOrdemServico
from funcionarios.models import Funcionario

class OrdemServicoForm(forms.ModelForm):
    class Meta:
        model = OrdemServico
        fields = [
            'cliente',
            'veiculo',
            'funcionario',
            'data_previsao',
            'status',
            'descricao_problema',
            'observacoes',
        ]

        labels = {
            'cliente': 'Cliente',
            'veiculo': 'Veículo',
            'funcionario': 'Mecânico responsável',
            'data_previsao': 'Previsão de conclusão',
            'status': 'Situação',
            'descricao_problema': 'Problema relatado',
            'observacoes': 'Observações',
        }

        widgets = {
            'data_previsao': forms.DateInput(attrs={'type': 'date'}),
            'descricao_problema': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Descreva o problema apresentado pelo cliente'
            }),
            'observacoes': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Informações adicionais'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['funcionario'].queryset = Funcionario.objects.filter(
            ativo=True
        )

    def clean(self):
        cleaned_data = super().clean()
        cliente = cleaned_data.get('cliente')
        veiculo = cleaned_data.get('veiculo')

        if cliente and veiculo and veiculo.cliente_id != cliente.id:
            self.add_error(
                'veiculo',
                'O veículo selecionado não pertence ao cliente informado.'
            )

        return cleaned_data

class ItemOrdemServicoForm(forms.ModelForm):
    class Meta:
        model = ItemOrdemServico
        fields = ['servico', 'quantidade', 'preco_unitario']

        labels = {
            'servico': 'Serviço',
            'quantidade': 'Quantidade',
            'preco_unitario': 'Preço unitário (R$)',
        }

        widgets = {
            'quantidade': forms.NumberInput(attrs={'min': 1}),
            'preco_unitario': forms.NumberInput(attrs={
                'step': '0.01',
                'min': '0'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Permite preencher automaticamente o preço do catálogo
        # quando um novo serviço é adicionado.
        self.fields['preco_unitario'].required = False

ItemOrdemServicoFormSet = inlineformset_factory(
    OrdemServico,
    ItemOrdemServico,
    form=ItemOrdemServicoForm,
    extra=1,
    can_delete=True,
)