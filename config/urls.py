
from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # Autenticação e painel
    path('', views.login_view, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.logout_view, name='logout'),

    # Módulos do sistema
    path('clientes/', include('clientes.urls')),
    path('veiculos/', include('veiculos.urls')),
    path('funcionarios/', include('funcionarios.urls')),
    path('servicos/', include('servicos.urls')),
    path('ordens-servico/', include('ordens_servico.urls')),
]