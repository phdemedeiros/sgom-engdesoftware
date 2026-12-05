
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q

from .models import Funcionario
from .forms import FuncionarioForm


@login_required
def lista_funcionarios(request):
    busca = request.GET.get('busca', '').strip()
    funcionarios = Funcionario.objects.all()

    if busca:
        funcionarios = funcionarios.filter(
            Q(nome__icontains=busca) |
            Q(cpf__icontains=busca) |
            Q(telefone__icontains=busca) |
            Q(cargo__icontains=busca)
        )

    return render(request, 'funcionarios/lista.html', {
        'funcionarios': funcionarios,
        'busca': busca,
        'total_funcionarios': Funcionario.objects.count(),
    })


@login_required
def adicionar_funcionario(request):
    form = FuncionarioForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Funcionário cadastrado com sucesso!')
        return redirect('funcionarios:lista')

    return render(request, 'funcionarios/formulario.html', {
        'form': form,
        'titulo': 'Adicionar funcionário',
    })


@login_required
def editar_funcionario(request, id):
    funcionario = get_object_or_404(Funcionario, id=id)
    form = FuncionarioForm(request.POST or None, instance=funcionario)

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Funcionário atualizado com sucesso!')
        return redirect('funcionarios:lista')

    return render(request, 'funcionarios/formulario.html', {
        'form': form,
        'titulo': 'Editar funcionário',
    })


@login_required
def excluir_funcionario(request, id):
    funcionario = get_object_or_404(Funcionario, id=id)

    if request.method == 'POST':
        try:
            funcionario.delete()
            messages.success(request, 'Funcionário excluído com sucesso!')
        except Exception:
            messages.error(
                request,
                'Não é possível excluir este funcionário porque ele está associado a ordens de serviço.'
            )
        return redirect('funcionarios:lista')

    return render(request, 'funcionarios/confirmar_exclusao.html', {
        'objeto': funcionario,
        'titulo': 'Excluir funcionário',
    })
