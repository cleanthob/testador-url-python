# Testador de URLs

Script desenvolvido em Python para verificar a disponibilidade de URLs, identificar códigos de resposta HTTP e medir o tempo de resposta de cada endereço.

## 📌 Sobre o projeto

O **Testador de URLs** é uma ferramenta de automação desenvolvida para facilitar a verificação de múltiplos endereços web.

A aplicação realiza a leitura de URLs a partir de um arquivo TXT, valida sua estrutura, consulta os endereços e registra os resultados em um arquivo CSV.

## ✨ Funcionalidades

- Leitura de múltiplas URLs a partir de um arquivo TXT.
- Validação de URLs utilizando expressões regulares (Regex).
- Verificação de disponibilidade dos endereços.
- Identificação de códigos de resposta HTTP.
- Tratamento de erros HTTP e problemas de conexão.
- Medição do tempo de resposta de cada URL.
- Exportação dos resultados para CSV.
- Identificação e exibição de URLs inválidas.

## 🛠️ Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Linguagem de programação |
| CSV | Exportação dos resultados |
| urllib | Requisições HTTP |
| Regex | Validação de URLs |
| Time | Medição do tempo de resposta |

## 📂 Estrutura do projeto

```text
testador-url-python/
├── main.py
├── urls.txt
└── resultado_urls.csv
```

| Arquivo | Descrição |
|---|---|
| `main.py` | Código principal da aplicação |
| `urls.txt` | Arquivo de entrada com as URLs |
| `resultado_urls.csv` | Arquivo gerado com os resultados das verificações |

## ⚙️ Instalação e execução

### Pré-requisitos

- Python 3.8 ou superior.

### 1. Clone o repositório

```bash
git clone https://github.com/cleanthob/testador-url-python.git
```

### 2. Entre na pasta do projeto

```bash
cd testador-url-python
```

### 3. Configure o arquivo de entrada

Crie um arquivo chamado `urls.txt` na raiz do projeto e adicione as URLs que deseja verificar, uma por linha.

Exemplo:

```text
https://www.google.com
https://www.github.com
https://www.python.org
https://www.exemplo-inexistente.com
```

### 4. Execute a aplicação

```bash
python main.py
```

Após a execução, os resultados serão salvos automaticamente no arquivo `resultado_urls.csv`.

## 📊 Resultado da verificação

O arquivo CSV contém as seguintes informações:

| Campo | Descrição |
|---|---|
| URL | Endereço verificado |
| Status code | Código de resposta HTTP |
| Resultado | Situação identificada |
| Tempo de resposta (s) | Tempo necessário para obter a resposta |

### Exemplos de resultados

- `200` — OK.
- `404` — Não Encontrado.
- `500` — Erro no Servidor.
- Outros códigos — Outro status.

## 🎯 Objetivo

O projeto foi desenvolvido para praticar automação com Python, manipulação de arquivos, requisições HTTP, validação de dados e tratamento de exceções.

Também demonstra a aplicação de scripts para automatizar tarefas de monitoramento e verificação de recursos web.

---

**Desenvolvido por Cleantho Beltrão**

[GitHub](https://github.com/cleanthob) · [LinkedIn](https://www.linkedin.com/in/cleantho-beltrao/)
