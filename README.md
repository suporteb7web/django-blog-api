# Django Blog API

API REST para um blog, construída com **Django** e **Django REST Framework**. O projeto oferece recursos de posts, categorias e comentários, autenticação por token e documentação interativa via OpenAPI (Swagger e ReDoc).

## Tecnologias

- Python 3.13+
- Django 6.0
- Django REST Framework
- drf-spectacular (documentação OpenAPI)
- django-filter, django-cors-headers
- drf-nested-routers (comentários aninhados em posts)
- SQLite (banco padrão em desenvolvimento)

## Pré-requisitos

- [Python](https://www.python.org/downloads/) 3.13 ou superior
- `pip` e `venv` (incluídos na instalação padrão do Python)

## Instalação

1. **Clone o repositório** (ou acesse a pasta do projeto):

   ```bash
   cd django-blog-api
   ```

2. **Crie e ative o ambiente virtual**:

   ```bash
   python3 -m venv venv
   source venv/bin/activate   # Linux/macOS
   # venv\Scripts\activate  # Windows
   ```

3. **Instale as dependências**:

   ```bash
   pip install -r requirements.txt
   ```

4. **Aplique as migrações do banco de dados**:

   ```bash
   python manage.py migrate
   ```

5. **(Opcional) Crie um superusuário** para acessar o painel admin:

   ```bash
   python manage.py createsuperuser
   ```

6. **(Opcional) Crie um usuário e obtenha um token de autenticação**:

   Você pode criar usuários pelo admin (`/admin/`) ou pelo shell do Django. Para gerar um token após ter um usuário:

   ```bash
   python manage.py drf_create_token <username>
   ```

## Como iniciar o projeto

Com o ambiente virtual ativado, execute:

```bash
python manage.py runserver
```

A API ficará disponível em: **http://127.0.0.1:8000/**

## Documentação da API

Com o servidor em execução:

| Recurso        | URL                                         |
| -------------- | ------------------------------------------- |
| Schema OpenAPI | http://127.0.0.1:8000/api/schema            |
| Swagger UI     | http://127.0.0.1:8000/api/schema/swagger-ui |
| ReDoc          | http://127.0.0.1:8000/api/schema/redoc      |
| Admin Django   | http://127.0.0.1:8000/admin/                |

## Autenticação

A API usa **Token Authentication**. Endpoints de escrita (POST, PUT, PATCH, DELETE) exigem autenticação; leitura (GET) é pública na maioria dos recursos.

**Obter token** — `POST /api/login`

```json
{
  "username": "seu_usuario",
  "password": "sua_senha"
}
```

Resposta (exemplo):

```json
{
  "token": "abc123..."
}
```

Envie o token nas requisições protegidas:

```
Authorization: Token abc123...
```

## Endpoints principais

| Método                  | Endpoint                             | Descrição                              |
| ----------------------- | ------------------------------------ | -------------------------------------- |
| GET, POST               | `/api/posts`                         | Listar e criar posts                   |
| GET, PUT, PATCH, DELETE | `/api/posts/{id}`                    | Detalhe, atualizar e remover post      |
| GET, POST               | `/api/categories`                    | Listar e criar categorias              |
| GET, PUT, PATCH, DELETE | `/api/categories/{id}`               | Detalhe, atualizar e remover categoria |
| GET, POST               | `/api/posts/{post_id}/comments`      | Comentários de um post                 |
| GET, PUT, PATCH, DELETE | `/api/posts/{post_id}/comments/{id}` | Detalhe de comentário                  |
| POST                    | `/api/login`                         | Login e obtenção de token              |

### Filtros e busca (posts)

- **Filtro**: `?category__slug=slug-da-categoria` e `?author__username=nome`
- **Busca**: `?search=termo` (título e conteúdo)
- **Ordenação**: `?ordering=-created_at` ou `?ordering=title`

## Estrutura do projeto

```
django-blog-api/
├── core/           # Configurações e URLs do projeto
├── posts/          # App de posts, categorias e comentários
├── manage.py
├── requirements.txt
└── README.md
```

## Desenvolvimento

Para rodar os testes do app `posts`:

```bash
python manage.py test posts
```

## Licença

Este projeto é de uso educacional/portfólio.
