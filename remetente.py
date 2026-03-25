"""
remetente.py — Conexão SMTP e envio de e-mails
"""

import smtplib
import logging
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

from config import CONFIG

log = logging.getLogger(__name__)


def conectar_smtp() -> smtplib.SMTP | None:
    """Cria e retorna uma conexão autenticada com o servidor SMTP."""
    try:
        log.info(f"Conectando ao servidor {CONFIG['SMTP_HOST']}:{CONFIG['SMTP_PORT']}...")
        smtp = smtplib.SMTP(CONFIG["SMTP_HOST"], CONFIG["SMTP_PORT"], timeout=10)
        smtp.ehlo()
        smtp.starttls()
        smtp.login(CONFIG["EMAIL_REMETENTE"], CONFIG["SENHA_APP"])
        log.info("Conexão SMTP estabelecida com sucesso! ✅")
        return smtp

    except smtplib.SMTPAuthenticationError:
        log.error("Falha na autenticação. Verifique seu e-mail e senha de app.")
    except smtplib.SMTPConnectError:
        log.error("Não foi possível conectar ao servidor SMTP. Verifique sua internet.")
    except Exception as e:
        log.error(f"Erro inesperado na conexão: {e}")

    return None


def enviar_email(smtp: smtplib.SMTP, destinatario: str, assunto: str, corpo: str) -> bool:
    """
    Envia um e-mail em formato HTML.
    Retorna True se enviado com sucesso, False se falhou.
    """
    try:
        msg = MIMEMultipart("alternative")
        msg["From"]    = CONFIG["EMAIL_REMETENTE"]
        msg["To"]      = destinatario
        msg["Subject"] = assunto

        # Corpo em texto puro (fallback) e HTML
        msg.attach(MIMEText(corpo, "plain", "utf-8"))
        msg.attach(MIMEText(corpo, "html",  "utf-8"))

        smtp.sendmail(CONFIG["EMAIL_REMETENTE"], destinatario, msg.as_string())
        log.info(f"  ✅ Enviado para: {destinatario}")
        return True

    except smtplib.SMTPRecipientsRefused:
        log.error(f"  ❌ Destinatário recusado: {destinatario}")
    except smtplib.SMTPException as e:
        log.error(f"  ❌ Erro SMTP ao enviar para {destinatario}: {e}")
    except Exception as e:
        log.error(f"  ❌ Erro inesperado ao enviar para {destinatario}: {e}")

    return False
