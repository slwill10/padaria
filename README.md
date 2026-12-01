# Padaria da Maria — Projeto Django

Projeto simples para a atividade **Desenvolvimento de Aplicação Web Utilizando Django**, do IESB.

## Funcionalidades
- Catálogo com três produtos de exemplo
- Formulário para pedido de retirada (nome, produto, quantidade, horário)
- Gravação dos pedidos em banco SQLite
- Tela de confirmação do pedido
- Administração de produtos e pedidos em `/admin/`

## Como executar

Requer Python 3.10+ com pip.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/macOS:
# source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Abra http://127.0.0.1:8000/.

O comando `migrate` cadastra automaticamente os três produtos de exemplo.
Para acessar o painel de administração, execute `python manage.py createsuperuser` e entre em http://127.0.0.1:8000/admin/.

## Publicar no GitHub

Crie um repositório vazio em github.com e execute (substitua a URL pelo seu repositório):

```bash
git init
git add .
git commit -m "Projeto padaria Django"
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/padaria-django.git
git push -u origin main
```

**Observação:** o GitHub hospeda o código. Para publicar o site funcionando, é necessário um serviço de hospedagem de aplicações Django, o que não foi pedido explicitamente no PDF.

## Avisos
- Projeto acadêmico demonstrativo, não é sistema comercial pronto.
- Pagamento será feito presencialmente; não há integração de pagamentos nem envio de notificações.
- Antes de produção, configure SECRET_KEY, DEBUG e ALLOWED_HOSTS corretamente.
