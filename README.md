# 📡 API de Monitoramento de Dispositivos (Simulação IoT)

## 📖 Sobre o projeto

Esta é uma API desenvolvida com FastAPI para simular o monitoramento de dispositivos IoT.

O sistema permite o envio e consulta de dados como se fossem sensores reais (ex: tensão, corrente, temperatura), sendo útil para testes e prototipação de pipelines de dados.

---

## 🎯 Objetivo

Este projeto foi criado com foco em aprendizado prático de:

* Desenvolvimento de APIs REST
* Integração entre serviços (simulação de dispositivos)
* Estrutura inicial de sistemas de coleta de dados
* Conceitos aplicados a IoT + Engenharia de Dados

---

## 🧱 Estrutura do projeto

```
api_com_python/
│
├── main.py          # API (FastAPI)
├── simulator.py     # Simulador de envio de dados
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Tecnologias utilizadas

* Python
* FastAPI
* Uvicorn
* Requests

---

## 🚀 Como executar

### 1. Clonar o repositório

```
git clone https://github.com/SEU_USUARIO/API_de_monitoramento_de_dispositivos.git
cd API_de_monitoramento_de_dispositivos
```

---

### 2. Criar ambiente virtual

```
python -m venv venv
```

---

### 3. Ativar ambiente

**Windows (Git Bash):**

```
source venv/Scripts/activate
```

**Windows (PowerShell):**

```
venv\Scripts\Activate
```

---

### 4. Instalar dependências

```
pip install -r requirements.txt
```

---

### 5. Rodar a API

```
python -m uvicorn main:app --reload
```

A API estará disponível em:

```
http://127.0.0.1:8000
```

Documentação interativa:

```
http://127.0.0.1:8000/docs
```

---

## 🧪 Simulação de dispositivos

Para simular envio automático de dados:

```
python simulator.py
```

O script envia dados periódicos para a API simulando sensores reais.

---

## 🔌 Endpoints principais

### Enviar dados do dispositivo

```
POST /devices/{device_id}/data
```

Exemplo:

```json
{
  "voltage": 220,
  "current": 5,
  "timestamp": "2026-03-27T15:00:00"
}
```

---

### Consultar dados de um dispositivo

```
GET /devices/{device_id}/data
```

---

## 🔄 Como o sistema funciona

1. O simulador gera dados aleatórios
2. Envia para a API via HTTP
3. A API armazena os dados em memória
4. Os dados podem ser consultados via endpoints

---

## ⚠️ Limitações

* Dados armazenados apenas em memória
* Sem persistência (banco de dados)
* Sem autenticação
* Sem validação avançada

---

## 🚀 Próximas melhorias

* Integração com banco de dados (PostgreSQL)
* Dashboard com visualização (Grafana ou Power BI)
* Validação de dados com Pydantic
* Autenticação de dispositivos
* Deploy em nuvem

---

## 📌 Status

Projeto em evolução com foco educacional e prática em APIs e dados.

---

## 👨‍💻 Autor

Lucas Carvalho
