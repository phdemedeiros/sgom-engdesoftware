
from django.db import models


class Funcionario(models.Model):

    CARGOS = [
        ('GERENTE', 'Gerente'),
        ('MECANICO', 'Mecânico'),
        ('ATENDENTE', 'Atendente'),
        ('AUXILIAR', 'Auxiliar'),
    ]

    nome = models.CharField(max_length=150)
    cpf = models.CharField(max_length=14, unique=True)
    telefone = models.CharField(max_length=20)
    email = models.EmailField(blank=True, null=True)
    cargo = models.CharField(max_length=20, choices=CARGOS)
    data_admissao = models.DateField()

    ativo = models.BooleanField(default=True)

    def __str__(self):
        return f'{self.nome} - {self.get_cargo_display()}'

    class Meta:
        verbose_name = 'Funcionário'
        verbose_name_plural = 'Funcionários'
        ordering = ['nome']
