# 📧 Enviador Automático de E-mails

Sistema em Python para envio de e-mails em massa com **personalização por contato**, templates prontos e geração automática de relatório de envios.

---

## 🚀 Funcionalidades

- ✅ Envio em massa a partir de uma planilha CSV
- ✅ Personalização com `{nome}`, `{email}`, `{empresa}`
- ✅ Templates prontos + opção de mensagem personalizada
- ✅ Relatório de envios salvo automaticamente em CSV
- ✅ Delay entre envios para não cair em spam
- ✅ Tratamento de erros com logging completo

---

## 🛠️ Tecnologias

| Biblioteca  | Uso                            |
|-------------|--------------------------------|
| `smtplib`   | Conexão e envio via SMTP       |
| `email`     | Montagem do e-mail em HTML     |
| `csv`       | Leitura de contatos            |
| `logging`   | Logs no terminal               |

> Apenas bibliotecas nativas do Python — nenhuma instalação extra necessária!

---

## ⚙️ Configuração

### 1. Gere uma Senha de App no Gmail
1. Acesse: https://myaccount.google.com/apppasswords
2. Selecione **"Outro (nome personalizado)"**
3. Digite `email_sender` e clique em **Gerar**
4. Copie a senha de 16 caracteres

### 2. Preencha o `config.py`
```python
CONFIG = {
    "EMAIL_REMETENTE": "seuemail@gmail.com",
    "SENHA_APP":       "xxxx xxxx xxxx xxxx",
    ...
}
```

### 3. Preencha o `contatos.csv`
```csv
nome,email,empresa
João Silva,joao@email.com,Tech Ltda
```

---

## ▶️ Como usar

```bash
# Instalar dependências (apenas requests, para futuras extensões)
pip install -r requirements.txt

# Executar
python main.py
```

---

## 📁 Estrutura do projeto

```
email_sender/
│
├── main.py          # Menu interativo e fluxo principal
├── config.py        # Configurações de e-mail e SMTP
├── leitor.py        # Leitura do CSV e personalização
├── remetente.py     # Conexão SMTP e envio
├── relatorio.py     # Geração de relatório
├── contatos.csv     # Lista de contatos
├── requirements.txt
├── README.md
└── output/          # Relatórios gerados automaticamente
    └── relatorio_TIMESTAMP.csv
```

---

## 📊 Exemplo de relatório gerado

```
=============================================
  📊 RELATÓRIO DE ENVIOS
=============================================
  Total de contatos : 3
  ✅ Enviados        : 3
  ❌ Falhas          : 0
  Taxa de sucesso   : 100.0%
=============================================
```

---

## ⚠️ Boas práticas implementadas

- ✅ Senha de App (nunca a senha principal)
- ✅ Delay entre envios para evitar bloqueio
- ✅ Validação de e-mails no CSV
- ✅ Try/except em todas as operações de rede
- ✅ E-mail em formato HTML com fallback em texto

---

## 👨‍💻 Autor

**Kayque Moura Gregorio** — [LinkedIn](https://www.linkedin.com/in/kayque-gregorio-b8a1133a4/) · [GitHub](https://github.com/Kayquebrigadeiro)
