from django.contrib import admin
from .models import  Categoria,Equipamento,Solicitacao
# Register your models here.
@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display=['nome']
    search_fields=['nome']

@admin.register(Equipamento)
class EquipamentoAdmin(admin.ModelAdmin):
    list_display=['nome','categoria','disponivel']
    list_display_links=['nome']
    list_filter=['disponivel']
    search_fields=['nome']
    list_editable=['disponivel']

@admin.register(Solicitacao)
class SolicitacaoAdmin(admin.ModelAdmin):
    list_display =['equipamento','usuario','data_solicitacao','atendida']
    list_filter=['atendida']
    ordering=['-data_solicitacao']
    list_editable=['atendida']