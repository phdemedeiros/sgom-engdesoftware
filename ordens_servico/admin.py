
from django.contrib import admin
from .models import OrdemServico, ItemOrdemServico


class ItemOrdemServicoInline(admin.TabularInline):
    model = ItemOrdemServico
    extra = 1


@admin.register(OrdemServico)
class OrdemServicoAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'cliente',
        'veiculo',
        'funcionario',
        'status',
        'data_abertura',
        'data_previsao',
    )

    search_fields = (
        'cliente__nome',
        'veiculo__placa',
        'funcionario__nome',
    )

    list_filter = (
        'status',
        'data_abertura',
    )

    inlines = [ItemOrdemServicoInline]


@admin.register(ItemOrdemServico)
class ItemOrdemServicoAdmin(admin.ModelAdmin):

    list_display = (
        'ordem_servico',
        'servico',
        'quantidade',
        'preco_unitario',
    )

    search_fields = (
        'servico__nome',
        'ordem_servico__id',
    )
