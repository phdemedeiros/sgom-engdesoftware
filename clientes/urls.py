
from django.urls import path
from . import views

app_name = 'clientes'

urlpatterns = [
    path('', views.lista_clientes, name='lista'),
    path('adicionar/', views.adicionar_cliente, name='adicionar'),
    path('editar/<int:id>/', views.editar_cliente, name='editar'),
    path('excluir/<int:id>/', views.excluir_cliente, name='excluir'),
]
