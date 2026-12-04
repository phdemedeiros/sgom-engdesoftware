
from django.contrib import admin
from .models import Funcionario


@admin.register(Funcionario)
class FuncionarioAdmin(admin.ModelAdmin):

    list_display = (
        'nome',
        'cpf',
        'telefone',
        'cargo',
        'data_admissao',
        'ativo'
    )

    search_fields = ('nome', 'cpf', 'telefone')

    list_filter = ('cargo', 'ativo')
