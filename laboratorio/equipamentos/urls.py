from django.urls import path
from . import views
app_name = 'equipamentos'
urlpatterns = [
    path('',views.principal,name='principal'),
    path('equipamentos/',views.lista,name='lista'),
    path('equipamentos/<int:id>',views.detalhe,name='detalhe'),
    path('equipamentos/<int:id>/solicitar',views.solicitar,name='solicitar'),
    path('minhas-solicitacoes/',views.minhas_solicitacoes,name='minhas_solicitacoes'),
]
