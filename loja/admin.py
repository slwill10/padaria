from django.contrib import admin
from .models import Produto, Pedido
@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ('nome','preco','disponivel')
@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ('id','cliente','produto','quantidade','horario_retirada','criado_em')
    readonly_fields = ('criado_em',)
