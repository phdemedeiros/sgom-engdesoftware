
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q

from .models import Veiculo
from .forms import VeiculoForm


@login_required
def lista_veiculos(request):
    busca = request.GET.get('busca', '').strip()
    veiculos = Veiculo.objects.select_related('cliente').all()

    if busca:
        veiculos = veiculos.filter(
            Q(marca__icontains=busca) |
            Q(modelo__icontains=busca) |
            Q(placa__icontains=busca) |
            Q(cliente__nome__icontains=busca)
        )

    return render(request, 'veiculos/lista.html', {
        'veiculos': veiculos,
        'busca': busca,
        'total_veiculos': Veiculo.objects.count(),
    })


@login_required
def adicionar_veiculo(request):
    form = VeiculoForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Veículo cadastrado com sucesso!')
        return redirect('veiculos:lista')

    return render(request, 'veiculos/formulario.html', {
        'form': form,
        'titulo': 'Adicionar veículo',
    })


@login_required
def editar_veiculo(request, id):
    veiculo = get_object_or_404(Veiculo, id=id)
    form = VeiculoForm(request.POST or None, instance=veiculo)

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Veículo atualizado com sucesso!')
        return redirect('veiculos:lista')

    return render(request, 'veiculos/formulario.html', {
        'form': form,
        'titulo': 'Editar veículo',
        'veiculo': veiculo,
    })


@login_required
def excluir_veiculo(request, id):
    veiculo = get_object_or_404(Veiculo, id=id)

    if request.method == 'POST':
        try:
            veiculo.delete()
            messages.success(request, 'Veículo excluído com sucesso!')
            return redirect('veiculos:lista')
        except Exception:
            messages.error(
                request,
                'Não é possível excluir este veículo porque ele possui ordens de serviço associadas.'
            )
            return redirect('veiculos:lista')

    return render(request, 'veiculos/confirmar_exclusao.html', {
        'objeto': veiculo,
        'titulo': 'Excluir veículo',
    })
