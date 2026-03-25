"""
config.py — Configurações do servidor de e-mail
================================================
IMPORTANTE: Use uma Senha de App do Gmail, NÃO sua senha normal!
Como gerar: https://myaccount.google.com/apppasswords
  1. Acesse o link acima
  2. Selecione "Outro (nome personalizado)"
  3. Digite "email_sender" e clique em Gerar
  4. Cole a senha gerada em SENHA_APP abaixo
"""

CONFIG = {
    "SMTP_HOST":           "smtp.gmail.com",
    "SMTP_PORT":           587,
    "EMAIL_REMETENTE":     "",   # ex: seuemail@gmail.com
    "SENHA_APP":           "",   # senha de app de 16 caracteres
    "DELAY_ENTRE_ENVIOS":  2,    # segundos entre cada envio
}
