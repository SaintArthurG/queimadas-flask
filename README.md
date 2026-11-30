# Monitor Simples de Queimadas no Brasil (Flask + API SISFOGO)

## 1. Descrição do projeto

- **Autor:** Arthur Henrique dos Santos Sousa Alves de Godoy
- **Disciplina:** Computação para Engenharia (CPE) — Turma A (2º Semestre de 2026)
- **Professora:** Claudia Abbas (`barenco-max`)

Este projeto resolve o problema de consultar e visualizar, de forma simples e rápida no navegador, dados públicos sobre ocorrências de incêndios florestais no Brasil registrados pelo **SISFOGO (IBAMA)**.

### O que o programa recebe, processa e apresenta

- **Recebe:** requisições HTTP da API pública do SISFOGO (`https://sisfogo.sistema.gov.br/api/v1/roi/publico`) e, opcionalmente, a quantidade de registros selecionada pelo usuário na tela (`10`, `15`, `30` ou `50`).
- **Processa:** realiza a chamada à API com `requests`, lê o retorno em JSON, extrai os campos principais de cada ocorrência (número do ROI, data de início, UF, município, bioma, área queimada estimada, indicação de combate e status) e calcula o total de registros exibidos e quantos tiveram combate registrado.
- **Apresenta:** uma página HTML simples servida pelo **Flask** contendo um seletor de quantidade de registros, três cartões de resumo e uma tabela com as ocorrências retornadas pela API.

---

## 2. Requisitos de instalação e estrutura do projeto

- **Python:** versão **3.13.7** (compatível com Python 3.11 ou superior).
- **Git:** necessário para clonar o repositório.
- **Ferramentas externas:** nenhuma além de Python, Git e acesso à internet para consultar a API pública.
- **Bibliotecas externas (listadas em `requirements.txt`):**
  - `Flask==3.1.3`
  - `requests==2.34.2`
  - *(Demais pacotes listados no `requirements.txt` são dependências diretas do Flask e do requests, com versões exatas testadas.)*
- **Módulos da biblioteca padrão:** nenhum módulo extra precisa ser instalado via `pip` (o projeto não exige instalação de bibliotecas padrão à parte).
- **Sistemas operacionais testados:** Microsoft Windows 11 Pro (compatível também com macOS e Linux).

### Arquivo principal e pastas importantes

```text
queimadas-flask/
├── app.py                  # Arquivo principal da aplicação Flask e consulta à API
├── templates/
│   └── index.html          # Página HTML básica que exibe os cartões e a tabela
├── static/
│   └── style.css           # Folha de estilos CSS simples da página
├── requirements.txt        # Dependências externas com versões testadas
├── .gitignore              # Ignora .venv/, __pycache__/, segredos e arquivos locais
└── README.md               # Documentação de instalação e execução
```

---

## 3. Clonagem do repositório

Abra o terminal e execute os comandos abaixo para clonar o repositório e acessar a pasta criada *(substitua o usuário ou nome do repositório caso publique com outro endereço no GitHub)*:

```bash
git clone https://github.com/SaintArthurG/queimadas-flask.git
cd queimadas-flask
```

---

## 4. Instalação das dependências

Crie e ative um ambiente virtual exclusivo para o projeto e instale as bibliotecas descritas no arquivo `requirements.txt`.

### No Windows — Prompt de Comando (`cmd.exe`)

```bat
py -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
```

### No Windows — PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### No macOS ou Linux — Terminal (`bash` / `zsh`)

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

---

## 5. Execução e uso

Com o ambiente virtual ativado e dentro da pasta `queimadas-flask`, inicie o servidor Flask com o comando:

```bash
python app.py
```

Após iniciar, abra no navegador o seguinte endereço e rota:

```text
http://127.0.0.1:5000/
```

### Exemplo de uso e resultado esperado

1. Ao acessar `http://127.0.0.1:5000/`, a aplicação consulta automaticamente os `15` registros mais recentes da API do SISFOGO e exibe na tela os três cartões de resumo (total de registros na base da API, registros exibidos e ocorrências com combate registrado) seguidos da tabela HTML com número do ROI, data de início, UF, município, bioma, área estimada, indicação de combate e status.
2. Ao selecionar `10 registros` no seletor **"Quantidade de registros"** e clicar em **"Atualizar"** (acessando a rota `http://127.0.0.1:5000/?limite=10`), a página recarrega exibindo exatamente `10` linhas na tabela e atualizando os cartões de resumo (no teste realizado, a API retornou `1833` registros totais na base, `10` registros exibidos e `10` com combate registrado).

---

## 6. Arquivos e configurações

- **Fonte de dados (API pública):** o programa consulta diretamente o endpoint aberto do SISFOGO/IBAMA:
  ```text
  https://sisfogo.sistema.gov.br/api/v1/roi/publico
  ```
- **Planilhas, variáveis de ambiente e credenciais:** este projeto **não** utiliza planilhas locais, arquivos `.env`, senhas ou chaves de API. Nenhuma configuração adicional é necessária além da conexão com a internet durante a execução.
- *(Exemplo caso futuramente você utilize alguma configuração por variável de ambiente: não há variáveis obrigatórias no momento; se adicionar alguma no futuro, nunca envie chaves reais para o repositório.)*
