
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.db import transaction
from decimal import Decimal

from .models import OrdemServico
from .forms import OrdemServicoForm, ItemOrdemServicoFormSet

@login_required
def lista_ordens(request):
    busca = request.GET.get('busca', '').strip()
    status = request.GET.get('status', '')

    ordens = OrdemServico.objects.select_related(
        'cliente', 'veiculo', 'funcionario'
    ).all()

    if busca:
        ordens = ordens.filter(
            Q(cliente__nome__icontains=busca) |
            Q(veiculo__placa__icontains=busca) |
            Q(veiculo__modelo__icontains=busca) |
            Q(id__icontains=busca)
        )

    if status:
        ordens = ordens.filter(status=status)

    return render(request, 'ordens_servico/lista.html', {
        'ordens': ordens,
        'busca': busca,
        'status_selecionado': status,
        'status_choices': OrdemServico.STATUS_CHOICES,
        'total_ordens': OrdemServico.objects.count(),
    })

@login_required
def adicionar_ordem(request):
    form = OrdemServicoForm(request.POST or None)
    formset = ItemOrdemServicoFormSet(
        request.POST or None,
        instance=OrdemServico()
    )

    if request.method == 'POST' and form.is_valid() and formset.is_valid():
        with transaction.atomic():
            ordem = form.save()
            formset.instance = ordem
            itens = formset.save(commit=False)

            for item in formset.deleted_objects:
                item.delete()

            for item in itens:
                if not item.preco_unitario:
                    item.preco_unitario = item.servico.preco
                item.save()

        messages.success(request, 'Ordem de serviço cadastrada com sucesso!')
        return redirect('ordens_servico:lista')

    return render(request, 'ordens_servico/formulario.html', {
        'form': form,
        'formset': formset,
        'titulo': 'Nova ordem de serviço',
    })

@login_required
def editar_ordem(request, id):
    ordem = get_object_or_404(OrdemServico, id=id)

    form = OrdemServicoForm(request.POST or None, instance=ordem)
    formset = ItemOrdemServicoFormSet(
        request.POST or None,
        instance=ordem
    )

    if request.method == 'POST' and form.is_valid() and formset.is_valid():
        with transaction.atomic():
            form.save()
            itens = formset.save(commit=False)

            for item in formset.deleted_objects:
                item.delete()

            for item in itens:
                if not item.preco_unitario:
                    item.preco_unitario = item.servico.preco
                item.save()

        messages.success(request, 'Ordem de serviço atualizada com sucesso!')
        return redirect('ordens_servico:lista')

    return render(request, 'ordens_servico/formulario.html', {
        'form': form,
        'formset': formset,
        'titulo': f'Editar ordem #{ordem.id}',
        'ordem': ordem,
    })

@login_required
def excluir_ordem(request, id):
    ordem = get_object_or_404(OrdemServico, id=id)

    if request.method == 'POST':
        ordem.delete()
        messages.success(request, 'Ordem de serviço excluída com sucesso!')
        return redirect('ordens_servico:lista')

    return render(request, 'ordens_servico/confirmar_exclusao.html', {
        'ordem': ordem,
    })