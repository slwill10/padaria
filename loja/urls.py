from django.urls import path
from . import views
urlpatterns = [path('', views.inicio, name='inicio'), path('pedido/', views.fazer_pedido, name='pedido'), path('pedido/<int:pedido_id>/confirmacao/', views.confirmacao, name='confirmacao')]
