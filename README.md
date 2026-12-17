
# SENTINELA URL 🛡️

## Inteligência Artificial aplicada à segurança digital

O **Sentinela URL** é uma aplicação desenvolvida como MVP para identificar possíveis tentativas de phishing por meio de técnicas de Machine Learning.

O sistema recebe um endereço eletrônico informado pelo usuário, analisa suas características estruturais e utiliza um modelo de classificação para identificar se a URL apresenta padrões associados a phishing ou se foi classificada como legítima.

O projeto foi desenvolvido como parte da pós-graduação em Engenharia de Software, na disciplina de Qualidade de Software, Segurança e Sistemas Inteligentes.

---

## 1. Objetivo do projeto

Desenvolver uma solução inteligente capaz de auxiliar na identificação de URLs potencialmente utilizadas em ataques de phishing.

O sistema utiliza características extraídas diretamente dos endereços eletrônicos, sem acessar ou executar o conteúdo dos sites analisados.

## 2. Como funciona

O funcionamento do Sentinela URL ocorre em cinco etapas:

1. O usuário informa uma URL na interface.
2. O frontend envia o endereço para o backend.
3. O backend extrai 29 características estruturais da URL.
4. O modelo de Machine Learning realiza a classificação.
5. O resultado é apresentado ao usuário.

### Resultados possíveis

- **Phishing:** o modelo identificou características associadas a URLs de phishing.
- **Legítima:** o modelo não identificou a URL como phishing.

Uma classificação como legítima não garante que o endereço seja seguro.

---

## 3. Machine Learning

Foi utilizado o dataset **PhiUSIIL Phishing URL Dataset**, disponibilizado pelo UCI Machine Learning Repository.

Fonte: https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset

### Características do dataset

- 235.795 registros originais.
- 56 colunas disponíveis.
- 235.370 URLs únicas após a remoção de duplicações.
- Duas classes de classificação.

### Preparação dos dados

- Análise exploratória.
- Verificação de valores ausentes.
- Identificação e remoção de URLs duplicadas.
- Extração de 29 características estruturais.
- Separação dos dados em treinamento e teste utilizando Holdout (80/20).
- Padronização e normalização.
- Validação cruzada estratificada.

### Algoritmos utilizados

Foram treinados e comparados quatro algoritmos clássicos:

- K-Nearest Neighbors (KNN).
- Árvore de Classificação (Decision Tree).
- Naive Bayes (GaussianNB).
- Support Vector Machine (LinearSVC).

A otimização dos hiperparâmetros foi realizada utilizando GridSearchCV.

### Modelo selecionado

A Árvore de Classificação apresentou o melhor resultado na comparação realizada.

| Métrica | Resultado |
|---|---:|
| Acurácia | 99,58% |
| Precisão para phishing | 99,87% |
| Recall para phishing | 99,14% |
| F1-score para phishing | 99,51% |

Esses resultados correspondem à avaliação no conjunto de teste utilizado no experimento e não representam uma garantia de desempenho em URLs externas ou futuras.

O modelo foi exportado utilizando Joblib e é carregado diretamente pelo backend.

---

## 4. Tecnologias utilizadas

### Machine Learning
- Python
- Scikit-Learn
- Pandas
- NumPy
- Joblib

### Backend
- Python
- Flask
- Flask-CORS

### Frontend
- HTML5
- CSS3
- JavaScript

### Qualidade de Software
- PyTest
- Testes automatizados de desempenho

---

## 5. Estrutura do projeto

```text
Sentinela-URL/
│
├── backend/
│   ├── app.py
│   ├── extrator.py
│   ├── testar_modelo.py
│   └── modelo/
│       └── sentinela_url_modelo.joblib
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── tests/
│   ├── test_modelo.py
│   └── sentinela_url_benchmark.csv
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

## 6. Execução do projeto

A aplicação pode ser executada localmente, sem necessidade de hospedagem externa.

### 6.1. Clonar o repositório

```bash
git clone URL_DO_REPOSITORIO
```

### 6.2. Entrar na pasta do projeto

```bash
cd Sentinela-URL
```

### 6.3. Criar o ambiente virtual

No Windows:

```powershell
py -3.13 -m venv .venv
```

### 6.4. Ativar o ambiente virtual

```powershell
.\.venv\Scripts\Activate.ps1
```

### 6.5. Instalar as dependências

```powershell
python -m pip install -r requirements.txt
```

### 6.6. Executar o backend

Na raiz do projeto:

```powershell
python -m backend.app
```

O backend estará disponível em:

http://127.0.0.1:5000

### 6.7. Executar o frontend

Abra um segundo terminal na raiz do projeto e execute:

```powershell
python -m http.server 5500 --directory frontend
```

A aplicação estará disponível em:

http://localhost:5500

---

## 7. Rotas da API

| Método | Rota | Função |
|---|---|---|
| GET | `/` | Verifica o funcionamento da API |
| POST | `/prever` | Recebe uma URL e retorna sua classificação |

### Exemplo de requisição

```json
{
  "url": "https://exemplo.com/login?user=123"
}
```

### Exemplo de resposta

```json
{
  "url": "https://exemplo.com/login?user=123",
  "classe": 0,
  "resultado": "Phishing",
  "mensagem": "Classificação realizada com sucesso."
}
```

---

## 8. Testes automatizados

O projeto utiliza PyTest para verificar se o modelo carregado continua atendendo aos requisitos mínimos de desempenho estabelecidos.

### Critérios mínimos

| Métrica | Limite |
|---|---:|
| Precisão para phishing | 99% |
| Recall para phishing | 98% |
| F1-score para phishing | 98,5% |

### Executar os testes

Na raiz do projeto:

```powershell
python -m pytest tests/test_modelo.py -v
```

O teste utiliza um conjunto fixo de referência para verificar o comportamento do modelo.

Esse benchmark foi extraído do conjunto de teste utilizado no experimento e funciona como referência para testes de regressão, não como validação externa independente.

---

## 9. Segurança e privacidade

O Sentinela URL considera práticas de desenvolvimento seguro:

- Validação dos dados recebidos pela API.
- Limitação do tamanho da URL informada.
- Restrição das origens permitidas pelo CORS durante o desenvolvimento.
- Não realização de requisições aos sites analisados.
- Não execução de conteúdo externo.
- Processamento local das características da URL.
- Não armazenamento de histórico de endereços analisados.

Em futuras evoluções, poderão ser aplicadas técnicas adicionais de anonimização, mascaramento de parâmetros e proteção de informações pessoais.

---

## 10. Limitações do projeto

O Sentinela URL é um MVP acadêmico e experimental.

A classificação é baseada exclusivamente em características estruturais dos endereços eletrônicos e no comportamento aprendido pelo modelo durante o treinamento.

O sistema não consulta listas externas de ameaças, não verifica a reputação dos domínios e não garante a segurança de uma URL classificada como legítima.

Portanto, seu resultado deve ser utilizado como uma indicação auxiliar de risco, e não como certificação de segurança.

---

## 11. Considerações finais

O projeto demonstra a integração entre técnicas clássicas de Machine Learning, desenvolvimento Full Stack, testes automatizados e boas práticas de segurança de software.

A proposta é estabelecer uma base tecnológica que possa evoluir futuramente para uma ferramenta mais completa de apoio à identificação de ameaças digitais.

**Sentinela URL — Inteligência para reconhecer possíveis ameaças antes do clique.**
