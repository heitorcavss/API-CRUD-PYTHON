# API CRUD - Gerenciamento Escolar 🎓

Uma API REST robusta para gerenciar estudantes, professores, disciplinas e matrículas escolares. Desenvolvida em Python com FastAPI e PostgreSQL.

## 🚀 Tecnologias

- **FastAPI** - Framework web moderno e de alto desempenho
- **SQLAlchemy** - ORM para manipulação de dados
- **PostgreSQL** - Banco de dados relacional
- **Pydantic** - Validação de dados
- **Python 3.8+**

## 📋 Pré-requisitos

- Python 3.8 ou superior
- PostgreSQL instalado e rodando
- pip (gerenciador de pacotes Python)

## 🔧 Instalação

### 1. Clonar o repositório

```bash
git clone https://github.com/heitorcavss/API-CRUD-PYTHON.git
cd API-CRUD-PYTHON
```

### 2. Criar e ativar ambiente virtual

**Windows:**
```bash
python -m venv venv
.\venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto:

```bash
cp .env.example .env
```

Edite o `.env` com suas credenciais do PostgreSQL:

```
DATABASE_URL=postgresql://usuario:senha@localhost:5432/db_school
```

### 5. Rodar a aplicação

```bash
uvicorn main:app --reload
```

A API estará disponível em: `http://localhost:8000`

Documentação interativa: `http://localhost:8000/docs`

---

## 📚 Endpoints

### **Estudantes**

#### Criar estudante
```http
POST /estudantes/
Content-Type: application/json

{
  "nome": "João Silva",
  "email": "joao@example.com",
  "perfil": {
    "idade": 18,
    "endereco": "Rua das Flores, 123"
  }
}
```

**Resposta (201):**
```json
{
  "id": 1,
  "nome": "João Silva",
  "email": "joao@example.com",
  "perfil": {
    "id": 1,
    "idade": 18,
    "endereco": "Rua das Flores, 123"
  }
}
```

#### Listar todos os estudantes
```http
GET /estudantes/
```

**Resposta (200):**
```json
[
  {
    "id": 1,
    "nome": "João Silva",
    "email": "joao@example.com",
    "perfil": {
      "id": 1,
      "idade": 18,
      "endereco": "Rua das Flores, 123"
    }
  }
]
```

#### Atualizar estudante
```http
PUT /estudantes/{estudante_id}
Content-Type: application/json

{
  "nome": "João Pedro Silva",
  "email": "joao.pedro@example.com",
  "perfil": {
    "idade": 19,
    "endereco": "Rua Nova, 456"
  }
}
```

#### Deletar estudante
```http
DELETE /estudantes/{estudante_id}
```

**Resposta (200):**
```json
{
  "detail": "Estudante deletado com sucesso"
}
```

---

### **Professores**

#### Criar professor
```http
POST /professores/
Content-Type: application/json

{
  "nome": "Dr. Carlos Mendes"
}
```

#### Listar todos os professores
```http
GET /professores/
```

#### Atualizar professor
```http
PUT /professores/{professor_id}
Content-Type: application/json

{
  "nome": "Dr. Carlos Silva Mendes"
}
```

#### Deletar professor
```http
DELETE /professores/{professor_id}
```

> ⚠️ **Nota:** Um professor não pode ser deletado se tiver disciplinas vinculadas.

---

### **Disciplinas**

#### Criar disciplina
```http
POST /disciplinas/
Content-Type: application/json

{
  "nome": "Matemática",
  "descricao": "Estudo de álgebra, geometria e cálculo",
  "id_professor": 1
}
```

#### Listar todas as disciplinas
```http
GET /disciplinas/
```

#### Atualizar disciplina
```http
PUT /disciplinas/{disciplina_id}
Content-Type: application/json

{
  "nome": "Matemática Avançada",
  "descricao": "Cálculo diferencial e integral",
  "id_professor": 1
}
```

#### Deletar disciplina
```http
DELETE /disciplinas/{disciplina_id}
```

---

### **Matrículas**

#### Criar matrícula
```http
POST /matriculas/
Content-Type: application/json

{
  "data": "2024-01-15",
  "id_estudante": 1,
  "id_disciplina": 1
}
```

#### Listar todas as matrículas
```http
GET /matriculas/
```

#### Atualizar matrícula
```http
PUT /matriculas/{matricula_id}
Content-Type: application/json

{
  "data": "2024-02-01",
  "id_estudante": 1,
  "id_disciplina": 2
}
```

#### Deletar matrícula
```http
DELETE /matriculas/{matricula_id}
```

---

## 📁 Estrutura do Projeto

```
API-CRUD-PYTHON/
├── main.py              # Endpoints e lógica da API
├── models.py            # Modelos de banco de dados (SQLAlchemy)
├── schemas.py           # Esquemas de validação (Pydantic)
├── database.py          # Configuração do banco de dados
├── requirements.txt     # Dependências do projeto
├── .env                 # Variáveis de ambiente (local)
├── .env.example         # Exemplo de configuração
├── .gitignore          # Arquivos ignorados pelo Git
└── README.md           # Este arquivo
```

### Descrição dos arquivos

- **`main.py`** - Contém todos os endpoints (rotas) da API e a lógica de manipulação de dados
- **`models.py`** - Define as tabelas do banco de dados e seus relacionamentos
- **`schemas.py`** - Define os esquemas de validação de entrada/saída de dados
- **`database.py`** - Configuração da conexão com PostgreSQL

---

## 🔐 Segurança

- Credenciais do banco de dados são armazenadas em variáveis de ambiente (`.env`)
- O arquivo `.env` **não é versionado** no Git
- Use `.env.example` como referência para configurar o ambiente

---

## 🧪 Testando a API

### Usando o Swagger (recomendado)

1. Acesse: `http://localhost:8000/docs`
2. Expanda os endpoints
3. Clique em "Try it out"
4. Preencha os parâmetros
5. Clique em "Execute"

### Usando cURL

```bash
# Criar estudante
curl -X POST "http://localhost:8000/estudantes/" \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "Maria Santos",
    "email": "maria@example.com",
    "perfil": {
      "idade": 17,
      "endereco": "Av. Principal, 789"
    }
  }'

# Listar estudantes
curl -X GET "http://localhost:8000/estudantes/"

# Deletar estudante
curl -X DELETE "http://localhost:8000/estudantes/1"
```

### Usando Postman

1. Importe as requisições acima no Postman
2. Configure as variáveis de ambiente (URL base, IDs, etc.)
3. Execute os testes

---

## 🐛 Tratamento de Erros

A API retorna os seguintes códigos de status HTTP:

| Código | Descrição |
|--------|-----------|
| `200` | Sucesso na requisição |
| `201` | Recurso criado com sucesso |
| `400` | Requisição inválida |
| `404` | Recurso não encontrado |
| `500` | Erro interno do servidor |

### Exemplo de erro

```json
{
  "detail": "Estudante not found"
}
```

---

## 📝 Notas de Desenvolvimento

### Relacionamentos

A API implementa relacionamentos complexos entre entidades:

- **Estudante ↔ Perfil** (1:1) - Um estudante tem um perfil
- **Estudante ↔ Matrícula** (1:N) - Um estudante pode ter múltiplas matrículas
- **Professor ↔ Disciplina** (1:N) - Um professor pode ensinar múltiplas disciplinas
- **Disciplina ↔ Matrícula** (1:N) - Uma disciplina pode ter múltiplas matrículas

### Cascade Delete

Quando um estudante é deletado, seu perfil e matrículas são deletados automaticamente (cascade).

---

## 🚀 Melhorias Futuras

- [ ] Autenticação e autorização (JWT)
- [ ] Paginação nos endpoints de listagem
- [ ] Filtros e busca avançada
- [ ] Tratamento mais detalhado de erros
- [ ] Testes unitários e de integração
- [ ] Deploy em produção (Docker, AWS, etc.)
- [ ] Logging e monitoramento

---

## 👨‍💻 Autor

Desenvolvido por **Heitor** como projeto de aprendizado em desenvolvimento backend com Python.

**GitHub:** [@heitorcavss](https://github.com/heitorcavss)  
**LinkedIn:** [heitorfgfc](https://linkedin.com/in/heitorfgfc)

---

## 📄 Licença

Este projeto é fornecido como está, sem licença específica. Sinta-se livre para usar, modificar e distribuir.

---

## 📞 Suporte

Encontrou um problema? Abra uma **Issue** no repositório com detalhes sobre o erro e como reproduzir.

---

**Desenvolvido com ❤️ em Python**
