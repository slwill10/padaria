from django.db import migrations, models
import django.db.models.deletion


def adicionar_produtos(apps, schema_editor):
    Produto = apps.get_model('loja', 'Produto')
    Produto.objects.bulk_create([
        Produto(nome='Pão francês', descricao='Crocante e fresquinho, por unidade.', preco='1.00'),
        Produto(nome='Pão de queijo', descricao='Quentinho e macio, por unidade.', preco='3.50'),
        Produto(nome='Bolo de cenoura', descricao='Fatia com cobertura de chocolate.', preco='7.00'),
    ])

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(name='Produto', fields=[('id', models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),('nome',models.CharField(max_length=100)),('descricao',models.CharField(max_length=200)),('preco',models.DecimalField(decimal_places=2,max_digits=8)),('disponivel',models.BooleanField(default=True))]),
        migrations.CreateModel(name='Pedido', fields=[('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),('cliente',models.CharField(max_length=100)),('quantidade',models.PositiveIntegerField()),('horario_retirada',models.TimeField()),('criado_em',models.DateTimeField(auto_now_add=True)),('produto',models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,to='loja.produto'))]),
        migrations.RunPython(adicionar_produtos, migrations.RunPython.noop),
    ]
