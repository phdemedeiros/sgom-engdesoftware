
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

from clientes.models import Cliente
from veiculos.models import Veiculo
from funcionarios.models import Funcionario
from ordens_servico.models import OrdemServico
from servicos.models import Servico


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    erro = None

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        usuario = authenticate(
            request,
            username=username,
            password=password
        )

        if usuario is not None:
            login(request, usuario)
            return redirect('dashboard')
        else:
            erro = 'Usuário ou senha inválidos.'

    return render(request, 'login.html', {'erro': erro})


@login_required
def dashboard(request):
    contexto = {
        'total_clientes': Cliente.objects.count(),
        'total_veiculos': Veiculo.objects.count(),
        'total_funcionarios': Funcionario.objects.count(),
        'total_servicos': Servico.objects.count(),
        'ordens_abertas': OrdemServico.objects.filter(status='ABERTA').count(),
        'ordens_andamento': OrdemServico.objects.filter(status='EM_ANDAMENTO').count(),
        'ultimas_ordens': OrdemServico.objects.select_related(
            'cliente', 'veiculo', 'funcionario'
        ).order_by('-data_abertura')[:5],
    }

    return render(request, 'dashboard.html', contexto)


@login_required
@require_POST
def logout_view(request):
    logout(request)
    return redirect('login')
