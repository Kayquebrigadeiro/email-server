"""
leitor.py — Leitura de contatos e personalização de mensagens
"""

import csv
import logging

log = logging.getLogger(__name__)


def ler_contatos(caminho: str) -> list[dict]:
    """Lê o CSV de contatos e retorna uma lista de dicionários válidos."""
    contatos = []

    try:
        with open(caminho, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)

            for i, linha in enumerate(reader, start=2):  # linha 1 = cabeçalho
                nome  = linha.get("nome", "").strip()
                email = linha.get("email", "").strip()

                if not nome or not email:
                    log.warning(f"Linha {i} ignorada — nome ou e-mail vazio.")
                    continue

                if "@" not in email or "." not in email:
                    log.warning(f"Linha {i} ignorada — e-mail inválido: {email}")
                    continue

                contatos.append({
                    "nome":    nome,
                    "email":   email,
                    "empresa": linha.get("empresa", "").strip(),
                })

    except FileNotFoundError:
        log.error(f"Arquivo não encontrado: {caminho}")
    except Exception as e:
        log.error(f"Erro ao ler contatos: {e}")

    log.info(f"{len(contatos)} contato(s) válido(s) carregado(s).")
    return contatos


def personalizar_mensagem(template: str, contato: dict) -> str:
    """Substitui as variáveis {nome}, {email}, {empresa} no template."""
    return (
        template
        .replace("{nome}",    contato.get("nome",    ""))
        .replace("{email}",   contato.get("email",   ""))
        .replace("{empresa}", contato.get("empresa", ""))
    )
