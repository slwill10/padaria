from django.shortcuts import render, redirect, get_object_or_404
from .forms import PedidoForm
from .models import Pedido, Produto

def inicio(request):
    produtos = Produto.objects.filter(disponivel=True).order_by('id')
    return render(request, 'loja/inicio.html', {'produtos': produtos})

def fazer_pedido(request):
    form = PedidoForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        pedido = form.save()
        return redirect('confirmacao', pedido_id=pedido.pk)
    return render(request, 'loja/pedido.html', {'form': form})

def confirmacao(request, pedido_id):
    pedido = get_object_or_404(Pedido, pk=pedido_id)
    return render(request, 'loja/confirmacao.html', {'pedido': pedido})
