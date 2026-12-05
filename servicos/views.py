
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q

from .models import Servico
from .forms import ServicoForm

@login_required
def lista_servicos(request):
    busca = request.GET.get('busca', '').strip()
    servicos = Servico.objects.all()

    if busca:
        servicos = servicos.filter(
            Q(nome__icontains=busca) |
            Q(descricao__icontains=busca)
        )

    return render(request, 'servicos/lista.html', {
        'servicos': servicos,
        'busca': busca,
        'total_servicos': Servico.objects.count(),
    })

@login_required
def adicionar_servico(request):
    form = ServicoForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Serviço cadastrado com sucesso!')
        return redirect('servicos:lista')

    return render(request, 'servicos/formulario.html', {
        'form': form,
        'titulo': 'Adicionar serviço',
    })

@login_required
def editar_servico(request, id):
    servico = get_object_or_404(Servico, id=id)
    form = ServicoForm(request.POST or None, instance=servico)

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Serviço atualizado com sucesso!')
        return redirect('servicos:lista')

    return render(request, 'servicos/formulario.html', {
        'form': form,
        'titulo': 'Editar serviço',
    })

@login_required
def excluir_servico(request, id):
    servico = get_object_or_404(Servico, id=id)

    if request.method == 'POST':
        try:
            servico.delete()
            messages.success(request, 'Serviço excluído com sucesso!')
        except Exception:
            messages.error(
                request,
                'Não é possível excluir este serviço porque ele está associado a ordens de serviço.'
            )
        return redirect('servicos:lista')

    return render(request, 'servicos/confirmar_exclusao.html', {
        'objeto': servico,
        'titulo': 'Excluir serviço',
    })