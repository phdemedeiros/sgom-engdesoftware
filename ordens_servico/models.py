
from django.db import models
from clientes.models import Cliente
from veiculos.models import Veiculo
from funcionarios.models import Funcionario
from servicos.models import Servico


class OrdemServico(models.Model):

    STATUS_CHOICES = [
        ('ABERTA', 'Aberta'),
        ('EM_ANDAMENTO', 'Em andamento'),
        ('AGUARDANDO_PECA', 'Aguardando peça'),
        ('CONCLUIDA', 'Concluída'),
        ('CANCELADA', 'Cancelada'),
    ]

    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.PROTECT,
        related_name='ordens_servico'
    )

    veiculo = models.ForeignKey(
        Veiculo,
        on_delete=models.PROTECT,
        related_name='ordens_servico'
    )

    funcionario = models.ForeignKey(
        Funcionario,
        on_delete=models.PROTECT,
        related_name='ordens_servico'
    )

    servicos = models.ManyToManyField(
        Servico,
        through='ItemOrdemServico',
        related_name='ordens_servico'
    )

    data_abertura = models.DateTimeField(auto_now_add=True)
    data_previsao = models.DateField(blank=True, null=True)
    data_conclusao = models.DateField(blank=True, null=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='ABERTA'
    )

    descricao_problema = models.TextField()
    observacoes = models.TextField(blank=True, null=True)

    def __str__(self):
        return f'OS #{self.id} - {self.cliente.nome}'

    @property
    def valor_total(self):
        return sum(
            item.subtotal for item in self.itens.all()
        )

    class Meta:
        verbose_name = 'Ordem de Serviço'
        verbose_name_plural = 'Ordens de Serviço'
        ordering = ['-data_abertura']


class ItemOrdemServico(models.Model):

    ordem_servico = models.ForeignKey(
        OrdemServico,
        on_delete=models.CASCADE,
        related_name='itens'
    )

    servico = models.ForeignKey(
        Servico,
        on_delete=models.PROTECT,
        related_name='itens_ordem'
    )

    quantidade = models.PositiveIntegerField(default=1)

    preco_unitario = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    @property
    def subtotal(self):
        return self.quantidade * self.preco_unitario

    def __str__(self):
        return f'{self.servico.nome} - OS #{self.ordem_servico_id}'

    class Meta:
        verbose_name = 'Item da Ordem de Serviço'
        verbose_name_plural = 'Itens das Ordens de Serviço'
        constraints = [
            models.UniqueConstraint(
                fields=['ordem_servico', 'servico'],
                name='unique_servico_por_ordem'
            )
        ]
