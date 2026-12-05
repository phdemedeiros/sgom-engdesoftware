
from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

from .models import Funcionario


User = get_user_model()


class FuncionarioForm(forms.ModelForm):

    username = forms.CharField(
        label='Nome de usuário',
        max_length=150,
        required=False,
        widget=forms.TextInput(attrs={
            'placeholder': 'Ex.: joao.silva',
            'autocomplete': 'username',
        })
    )

    password = forms.CharField(
        label='Senha',
        required=False,
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Digite uma senha',
            'autocomplete': 'new-password',
        })
    )

    confirm_password = forms.CharField(
        label='Confirmar senha',
        required=False,
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Digite a senha novamente',
            'autocomplete': 'new-password',
        })
    )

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

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Ao cadastrar, os dados de acesso são obrigatórios.
        if not self.instance.pk:
            self.fields['username'].required = True
            self.fields['password'].required = True
            self.fields['confirm_password'].required = True

    def clean_username(self):
        username = self.cleaned_data.get('username')

        if username and not self.instance.pk:
            if User.objects.filter(username=username).exists():
                raise ValidationError(
                    'Este nome de usuário já está em uso.'
                )

        return username

    def clean(self):
        cleaned_data = super().clean()

        if not self.instance.pk:
            password = cleaned_data.get('password')
            confirm_password = cleaned_data.get('confirm_password')

            if password and confirm_password:
                if password != confirm_password:
                    self.add_error(
                        'confirm_password',
                        'As senhas não são iguais.'
                    )
                else:
                    try:
                        validate_password(password)
                    except ValidationError as erro:
                        self.add_error('password', erro)

        return cleaned_data
