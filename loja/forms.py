from django import forms
from .models import Pedido, Produto

class PedidoForm(forms.ModelForm):
    class Meta:
        model = Pedido
        fields = ['cliente', 'produto', 'quantidade', 'horario_retirada']
        labels = {'cliente':'Seu nome','produto':'Produto','quantidade':'Quantidade','horario_retirada':'Horário para retirada'}
        widgets = {'horario_retirada':forms.TimeInput(attrs={'type':'time'},format='%H:%M'),'quantidade':forms.NumberInput(attrs={'min':1,'max':100})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['produto'].queryset = Produto.objects.filter(disponivel=True)
        self.fields['quantidade'].initial = 1

    def clean_quantidade(self):
        quantidade = self.cleaned_data['quantidade']
        if quantidade < 1 or quantidade > 100:
            raise forms.ValidationError('Informe uma quantidade entre 1 e 100.')
        return quantidade
