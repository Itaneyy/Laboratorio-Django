# Laboratorio-Django

## Laboratório de Equipamentos
 ---
Aplicação web desenvolvida com **Django** para organizar a solicitação de equipamentos de um laboratório. Qualquer pessoa pode consultar os equipamentos disponíveis, e usuários autenticados (com a permissão adequada) registram solicitações de interesse, que depois podem ser acompanhadas na própria plataforma.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.2-092E20?logo=django&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-8.x-4479A1?logo=mysql&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5-7952B3?logo=bootstrap&logoColor=white)

---

## 📖 Sobre o projeto

Este projeto foi o **trabalho final desenvolvida para uma disciplina da faculdade**. A proposta era construir, do zero, um sistema web completo com Django, passando por modelagem de dados, autenticação, controle de acesso por grupos e permissões, templates reaproveitáveis e painel administrativo.
### 💡 A ideia

Laboratórios costumam controlar o empréstimo de equipamentos (câmeras, projetores, notebooks, impressoras 3D...) por mensagens, planilhas ou papel. A intenção do sistema é centralizar isso:

- **Quem quer um equipamento** vê o que está disponível, filtra por categoria e registra a solicitação.
- **Quem administra o laboratório** cadastra categorias e equipamentos, acompanha as solicitações e marca quais já foram atendidas, tudo pelo Django Admin.

---

## ✨ Funcionalidades

| Funcionalidade | Rota | Nome da rota | Acesso |
|---|---|---|---|
| Página principal (3 equipamentos disponíveis mais recentes) | `/` | `equipamentos:principal` | Público |
| Lista de equipamentos disponíveis, com filtro por categoria | `/equipamentos/` | `equipamentos:lista` | Público |
| Detalhes do equipamento | `/equipamentos/<id>` | `equipamentos:detalhe` | Público |
| Solicitar equipamento | `/equipamentos/<id>/solicitar` | `equipamentos:solicitar` | Login + permissão de **adicionar** solicitação |
| Minhas solicitações | `minhas-solicitacoes/` | `equipamentos:minhas_solicitacoes` | Login + permissão de **visualizar** solicitação |
| Login / Logout (logout via `POST`) | `/login/` · `/logout/` | `sistema:login` · `sistema:logout` | Público / autenticado |
| Painel administrativo | `/admin/` | — | Administradores |

**Regras de negócio e detalhes de comportamento**

- Só equipamentos **disponíveis** aparecem na página principal e na lista.
- Equipamento indisponível não exibe o botão de solicitação, e mesmo acessando a URL de solicitação diretamente, o sistema **não aceita** o pedido.
- A solicitação nasce como **Pendente** (`atendida=False`) e pode ser marcada como **Atendida** pelo Admin.
- Uma categoria que possui equipamentos **não pode ser excluída** (`on_delete=PROTECT`).
- Excluir um equipamento ou usuário remove também as solicitações relacionadas (`on_delete=CASCADE`).
- Usuário não autenticado em área restrita é redirecionado para o login.
- Usuário autenticado **sem permissão** recebe uma página **403 personalizada**, com link de volta para a página inicial.

---

## 🔐 Grupos e permissões

O sistema não define papéis "na mão" dentro do código. Ele usa o mecanismo nativo de **grupos e permissões do Django**: cada grupo reúne um conjunto de permissões, e cada usuário recebe as permissões dos grupos aos quais pertence. As views verificam essas permissões com `@permission_required`, então para mudar quem pode fazer o quê basta editar os grupos no Admin, sem mexer no código.

Os grupos são criados e gerenciados no **Django Admin** (`/admin/` → *Grupos*):

| Grupo | Permissões | O que consegue fazer |
|---|---|---|
| **Solicitantes** | Adicionar e visualizar solicitações | Solicitar equipamentos **e** consultar as próprias solicitações |
| **Consulta** | Visualizar solicitações | Apenas consultar as próprias solicitações (não consegue solicitar) |
| *(sem grupo)* | Nenhuma | Navegar nas páginas públicas; recebe a página 403 nas áreas restritas |

Em outras palavras:

- **Solicitantes** é o perfil de quem realmente usa o sistema para pedir equipamentos. Possui `add_solicitacao` (necessária para solicitar) e `view_solicitacao` (necessária para ver "Minhas solicitações").
- **Consulta** é um perfil somente leitura. Possui apenas `view_solicitacao`: acompanha as solicitações, mas ao tentar solicitar um equipamento recebe o acesso negado.
- **Sem grupo** representa um usuário autenticado que ainda não recebeu nenhuma permissão. Está logado, mas não pode solicitar nem ver solicitações.

> 💡 Os usuários de teste **não devem ser superusuários**. Um superusuário ignora o sistema de permissões e tem acesso a tudo, o que esconderia o comportamento real dos grupos.

---

## 🚦 Comportamento de acesso

O acesso às páginas depende de dois fatores: se o usuário está **autenticado** e se possui a **permissão** necessária.

| Situação do usuário | Páginas públicas (início, lista, detalhes) | Solicitar equipamento | Minhas solicitações |
|---|---|---|---|
| Não autenticado | ✅ Acessa | ↪️ Redirecionado para o login | ↪️ Redirecionado para o login |
| Autenticado **sem permissão** (ex.: sem grupo) | ✅ Acessa | ⛔ Página 403 personalizada | ⛔ Página 403 personalizada |
| Grupo **Consulta** | ✅ Acessa | ⛔ Página 403 personalizada | ✅ Acessa |
| Grupo **Solicitantes** | ✅ Acessa | ✅ Acessa | ✅ Acessa |

Detalhes do fluxo:

- **Não autenticado em área restrita:** é enviado para a tela de login (`LOGIN_URL`).
- **Login feito diretamente pela tela de login:** o usuário é levado para a página principal (`LOGIN_REDIRECT_URL`).
- **Logout:** feito por `POST` (com token CSRF) e também retorna para a página principal (`LOGOUT_REDIRECT_URL`).
- **Autenticado sem permissão:** em vez de uma tela de erro genérica, vê uma **página 403 personalizada** com a mensagem de acesso não permitido e um link de volta para a página inicial.
- **Equipamento indisponível:** mesmo para quem tem permissão, o sistema não aceita a solicitação, inclusive se a URL for digitada diretamente no navegador.
- **Páginas públicas:** a página principal, a lista e os detalhes dos equipamentos ficam sempre abertos, sem necessidade de login.

---

## 🗂️ Modelos de dados

```
Categoria ──< Equipamento ──< Solicitacao >── User (Django)
```

- **Categoria**: `nome` (único, obrigatório), `descricao` (opcional). Ordenada por nome.
- **Equipamento**: `nome`, `descricao`, `categoria` (FK, `PROTECT`), `disponivel` (padrão `True`). Ordenado por nome.
- **Solicitacao**: `equipamento` (FK, `CASCADE`), `usuario` (FK para `User`, `CASCADE`), `data_solicitacao`, `atendida` (padrão `False`). Ordenada da mais recente para a mais antiga.


---

## 🛠️ Tecnologias utilizadas

- **Python 3.15+**
- **Django 5.2**
- **MySQL** (via `mysqlclient`)
- **Bootstrap 5** (via `django-bootstrap-v5`)
- **HTML + Django Template Language**

---

## 📁 Estrutura do projeto

```
laboratorio/
├── manage.py
├── config/                      # Configurações do projeto (settings, urls, wsgi, asgi)
├── equipamentos/                # App principal do domínio
│   ├── migrations/
│   ├── templates/
│   │   ├── base.html            # Template base (cabeçalho, menu, rodapé)
│   │   ├── 403.html             # Página de acesso não permitido
│   │   └── equipamentos/        # index, lista, detalhe, solicitar, minhas_solicitacoes
│   ├── admin.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
└── sistema/                     # App de autenticação (login e logout)
    ├── templates/sistema/login.html
    └── urls.py
```

---

## 🚀 Como executar

### 1. Pré-requisitos

Instale na sua máquina:

- [Python 3.10 ou superior](https://www.python.org/downloads/)
- [MySQL Server 8.x](https://dev.mysql.com/downloads/mysql/)
- [Git](https://git-scm.com/)

### 2. Clonar o repositório

```bash
git clone https://github.com/SEU-USUARIO/SEU-REPOSITORIO.git
cd SEU-REPOSITORIO/laboratorio
```

### 4. Instalar as dependências

```bash
pip install django==5.2.* mysqlclient django-bootstrap-v5
```

| Pacote | Para que serve |
|---|---|
| `django` | Framework web |
| `mysqlclient` | Driver de conexão com o MySQL |
| `django-bootstrap-v5` | Integração do Bootstrap 5 com os templates (app `django_bootstrap5`) |

### 5. Configurar o banco de dados

Acesse o MySQL e crie o banco de dados:

```sql
CREATE DATABASE laboratorio_prova CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

O projeto está configurado em `config/settings.py` para se conectar assim:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'laboratorio_prova',
        'USER': 'SEU-USUARIO',
        'PASSWORD': 'SUA-SENHA',
        'HOST': '127.0.0.1',
        'PORT': '3306',
    }
}
```

Para a conexão funcionar, substituia **SEU-USUARIO** e **SUA-SENHA** pelo seu usuário e senha para se conectar ao mysql 


> Esses dados servem apenas para ambiente de desenvolvimento local.

### 6. Aplicar as migrations

Os arquivos de migration já acompanham o projeto:

```bash
python manage.py migrate
```

### 7. Criar um superusuário (para acessar o Admin)

```bash
python manage.py createsuperuser
```

### 8. Iniciar o servidor

```bash
python manage.py runserver
```

Acesse:

- Sistema: <http://127.0.0.1:8000/>
- Admin: <http://127.0.0.1:8000/admin/>

---

## 🧭 Primeiros passos após a instalação

O banco começa vazio, então é preciso cadastrar os dados iniciais. **Usuários, grupos, categorias e equipamentos são cadastrados pelo Django Admin** (`/admin/`), pois o sistema não possui telas de cadastro para eles. Também seria possível inserir esses dados diretamente no MySQL, mas o Admin é bem mais prático e seguro (por exemplo, ele já cuida do *hash* das senhas dos usuários, algo que um `INSERT` manual não faz).

Siga esta ordem:

1. **Grupos** → crie os dois grupos e atribua as permissões:
   - `Solicitantes`: *Can add solicitação* e *Can view solicitação*
   - `Consulta`: *Can view solicitação*
2. **Usuários** → crie (sem marcar "superusuário"):
   - um usuário no grupo **Solicitantes**
   - um usuário no grupo **Consulta**
   - um usuário **sem grupo** (para testar a página 403)
3. **Categorias** → pelo menos duas (ex.: *Audiovisual*, *Informática*).
4. **Equipamentos** → alguns equipamentos distribuídos entre as categorias, incluindo **ao menos um indisponível**.
5. **Solicitações** → crie algumas e marque uma como **atendida** para ver os dois estados (Pendente / Atendida).


---

## 🎓 O que aprendi e utilizei neste projeto

- Django e arquitetura
- Banco de dados e modelagem, uso de orm
- Autenticação e autorização
- Views e regras de negócio
- Templates e interface
- Django Admin


---

## ⚠️ Limitações e escopo

Este projeto tem um escopo propositalmente enxuto. Ele foi pensado para praticar os fundamentos do Django, e não para ser um sistema completo de gestão de laboratório. O que **não** faz parte dele:

- **Uma solicitação registra apenas o interesse do usuário no equipamento.** Ela não é uma reserva nem um empréstimo formal.
- **Não há controle de estoque.** O sistema não sabe quantas unidades de cada equipamento existem; um equipamento é simplesmente "disponível" ou "indisponível".
- **Não há datas de empréstimo ou devolução.** Não existe período de uso, prazo ou controle de atraso.
- **Solicitações repetidas não são bloqueadas.** O mesmo usuário pode solicitar o mesmo equipamento várias vezes.
- **Não existe cadastro pelo site.** Usuários, grupos, categorias e equipamentos são criados exclusivamente pelo Django Admin (ou, se preferir, direto no banco MySQL, embora o Admin seja o caminho mais fácil).
- **Não há autocadastro nem recuperação de senha.** Quem cria as contas e define as permissões é o administrador.
- **Atender uma solicitação é uma ação do Admin.** Marcar uma solicitação como "atendida" é feito no painel administrativo; não há tela própria para isso nem notificação ao usuário.
- **Não há tela para cancelar ou editar solicitações** pelo lado do usuário.
- **Configuração voltada a desenvolvimento local**: `DEBUG` ligado, credenciais e `SECRET_KEY` no próprio `settings.py` e sem preparação para produção.
---


Desenvolvido por **Itaney**.


---