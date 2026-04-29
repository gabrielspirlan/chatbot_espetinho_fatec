# 🔥 Espetinho da Fatec - Chatbot

Este projeto é um assistente virtual inteligente criado com o framework **Rasa** para gerenciar pedidos em um espetinho temático da Fatec. O chatbot possui uma interface web moderna e um backend capaz de processar intenções, entidades e cálculos de preços.

## 🚀 Como Rodar o Projeto

### 1. Pré-requisitos
- **Python 3.10** (Recomendado para evitar conflitos de dependências).
- Ambiente virtual (venv) configurado.

### 2. Configuração do Ambiente
Abra o terminal na pasta do projeto e siga os comandos:

```powershell
# Entre na pasta do backend
cd rasa

# Ative o ambiente virtual
.\venv\Scripts\activate

# Instale as dependências (se ainda não instalou)
pip install rasa rasa-sdk
```

### 3. Treinamento
Sempre que alterar os arquivos `.yml` (nlu, domain, stories), você precisa treinar o robô:
```powershell
rasa train
```

### 4. Execução (São necessários 2 terminais)

**Terminal 1: Servidor de Ações (Cálculo de Preços)**
```powershell
rasa run actions
```

**Terminal 2: Servidor do Bot (Inteligência)**
```powershell
rasa run --enable-api --cors "*"
```

### 5. Abrir o Chat
Após os dois servidores estarem rodando (aguarde a mensagem "Rasa server is up and running"), basta abrir o arquivo:
👉 `chat.html` no seu navegador.

## 🍢 Funcionalidades
- Entendimento de pedidos de espetinhos e bebidas.
*   Cálculo automático de valor total.
*   Suporte para acompanhamentos grátis (farofa/vinagrete).
*   Interface moderna com efeito *Glassmorphism*.
*   Regras de fallback para perguntas não entendidas.

---
*Desenvolvido para a galera da Fatec! 🍢🔥*
