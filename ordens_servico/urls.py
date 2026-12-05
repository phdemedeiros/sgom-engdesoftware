
from django.urls import path
from . import views

app_name = 'ordens_servico'

urlpatterns = [
    path('', views.lista_ordens, name='lista'),
    path('adicionar/', views.adicionar_ordem, name='adicionar'),
    path('editar/<int:id>/', views.editar_ordem, name='editar'),
    path('excluir/<int:id>/', views.excluir_ordem, name='excluir'),
]