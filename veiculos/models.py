
from django.db import models
from clientes.models import Cliente


class Veiculo(models.Model):
    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.PROTECT,
        related_name='veiculos'
    )

    marca = models.CharField(max_length=100)
    modelo = models.CharField(max_length=100)
    ano = models.PositiveIntegerField()
    placa = models.CharField(max_length=10, unique=True)
    cor = models.CharField(max_length=50)
    quilometragem = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f'{self.marca} {self.modelo} - {self.placa}'

    class Meta:
        verbose_name = 'Veículo'
        verbose_name_plural = 'Veículos'
        ordering = ['modelo']
