
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.models import Group
from django.contrib.auth import get_user_model
from django.contrib import messages
from django.db.models import Q
from django.db import transaction

from .models import Funcionario
from .forms import FuncionarioForm


User = get_user_model()


@login_required
@permission_required('funcionarios.view_funcionario', raise_exception=True)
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
@permission_required('funcionarios.add_funcionario', raise_exception=True)
def adicionar_funcionario(request):
    form = FuncionarioForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        try:
            with transaction.atomic():
                # Salva os dados do funcionário.
                funcionario = form.save()

                # Cria a conta de acesso.
                usuario = User.objects.create_user(
                    username=form.cleaned_data['username'],
                    email=funcionario.email or '',
                    password=form.cleaned_data['password'],
                )

                # Cria ou recupera o grupo Funcionário.
                grupo, criado = Group.objects.get_or_create(
                    name='Funcionário'
                )

                usuario.groups.add(grupo)

                # Vincula a conta ao cadastro do funcionário.
                funcionario.usuario = usuario
                funcionario.save(update_fields=['usuario'])

            messages.success(
                request,
                'Funcionário cadastrado e conta de acesso criada com sucesso!'
            )
            return redirect('funcionarios:lista')

        except Exception as erro:
            messages.error(
                request,
                f'Não foi possível criar o funcionário: {erro}'
            )

    return render(request, 'funcionarios/formulario.html', {
        'form': form,
        'titulo': 'Adicionar funcionário',
    })


@login_required
@permission_required('funcionarios.change_funcionario', raise_exception=True)
def editar_funcionario(request, id):
    funcionario = get_object_or_404(Funcionario, id=id)
    form = FuncionarioForm(
        request.POST or None,
        instance=funcionario
    )

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(
            request,
            'Funcionário atualizado com sucesso!'
        )
        return redirect('funcionarios:lista')

    return render(request, 'funcionarios/formulario.html', {
        'form': form,
        'titulo': 'Editar funcionário',
    })


@login_required
@permission_required('funcionarios.delete_funcionario', raise_exception=True)
def excluir_funcionario(request, id):
    funcionario = get_object_or_404(Funcionario, id=id)

    if request.method == 'POST':
        try:
            with transaction.atomic():
                # Desativa a conta de acesso, se existir.
                if funcionario.usuario:
                    funcionario.usuario.is_active = False
                    funcionario.usuario.save(update_fields=['is_active'])

                funcionario.delete()

            messages.success(
                request,
                'Funcionário excluído com sucesso!'
            )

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
