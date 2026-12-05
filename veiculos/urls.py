
from django.urls import path
from . import views

app_name = 'veiculos'

urlpatterns = [
    path('', views.lista_veiculos, name='lista'),
    path('adicionar/', views.adicionar_veiculo, name='adicionar'),
    path('editar/<int:id>/', views.editar_veiculo, name='editar'),
    path('excluir/<int:id>/', views.excluir_veiculo, name='excluir'),
]
