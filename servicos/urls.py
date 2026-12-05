
from django.urls import path
from . import views

app_name = 'servicos'

urlpatterns = [
    path('', views.lista_servicos, name='lista'),
    path('adicionar/', views.adicionar_servico, name='adicionar'),
    path('editar/<int:id>/', views.editar_servico, name='editar'),
    path('excluir/<int:id>/', views.excluir_servico, name='excluir'),
]