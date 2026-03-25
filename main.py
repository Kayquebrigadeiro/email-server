"""
main.py — Enviador Automático de E-mails
=========================================
Uso: python main.py
"""

import os
import time
import logging
from config   import CONFIG
from leitor   import ler_contatos, personalizar_mensagem
from remetente import conectar_smtp, enviar_email
from relatorio import gerar_relatorio

# ── Logging ───────────────────────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)s  %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger(__name__)

# ── Templates de e-mail disponíveis ──────────────────────────────────────────
TEMPLATES = {
    "1": {
        "nome":    "Apresentação profissional",
        "assunto": "Olá, {nome}! Quero me apresentar",
        "corpo":   """
<h2>Olá, {nome}! 👋</h2>
<p>Espero que esteja bem!</p>
<p>Meu nome é <strong>[SEU NOME]</strong> e estou entrando em contato
para me apresentar profissionalmente.</p>
<p>Atuo na área de tecnologia e adoraria trocar experiências com você
{empresa}.</p>
<p>Fico à disposição!</p>
<br>
<p>Atenciosamente,<br><strong>[SEU NOME]</strong></p>
""",
    },
    "2": {
        "nome":    "Proposta comercial",
        "assunto": "{nome}, tenho uma proposta para {empresa}",
        "corpo":   """
<h2>Olá, {nome}!</h2>
<p>Tudo bem com você e com a equipe da <strong>{empresa}</strong>?</p>
<p>Estou entrando em contato para apresentar uma proposta que pode
agregar muito valor ao seu negócio.</p>
<p>Podemos agendar uma conversa rápida de 15 minutos?</p>
<br>
<p>Aguardo seu retorno,<br><strong>[SEU NOME]</strong></p>
""",
    },
    "3": {
        "nome":    "Mensagem personalizada (você digita)",
        "assunto": "",
        "corpo":   "",
    },
}


# ── Menu ──────────────────────────────────────────────────────────────────────

def menu_principal() -> dict:
    """Exibe o menu e retorna as escolhas do usuário."""

    print("\n" + "=" * 50)
    print("  📧 ENVIADOR AUTOMÁTICO DE E-MAILS")
    print("=" * 50)

    # Verificar configuração
    if not CONFIG["EMAIL_REMETENTE"] or not CONFIG["SENHA_APP"]:
        print("\n⚠️  ATENÇÃO: Preencha EMAIL_REMETENTE e SENHA_APP em config.py!")
        print("   Como gerar a senha de app: https://myaccount.google.com/apppasswords\n")
        exit(1)

    # 1. Arquivo de contatos
    print("\n📁 Arquivo de contatos:")
    print("   (padrão: contatos.csv — pressione Enter para usar)")
    caminho = input("   Caminho: ").strip() or "contatos.csv"

    if not os.path.exists(caminho):
        print(f"\n❌ Arquivo '{caminho}' não encontrado.")
        exit(1)

    # 2. Template
    print("\n✉️  Escolha o template de e-mail:")
    for k, v in TEMPLATES.items():
        print(f"   [{k}] {v['nome']}")

    while True:
        op = input("   Opção: ").strip()
        if op in TEMPLATES:
            break
        print("   Opção inválida. Tente novamente.")

    template = TEMPLATES[op].copy()

    if op == "3":
        template["assunto"] = input("\n   Assunto do e-mail: ").strip()
        print("   Corpo do e-mail (suporta HTML). Digite FIM em uma linha vazia para terminar:")
        linhas = []
        while True:
            linha = input()
            if linha.strip().upper() == "FIM":
                break
            linhas.append(linha)
        template["corpo"] = "\n".join(linhas)

    # 3. Confirmar envio
    print(f"\n📋 Resumo:")
    print(f"   Remetente : {CONFIG['EMAIL_REMETENTE']}")
    print(f"   Contatos  : {caminho}")
    print(f"   Template  : {template['nome']}")
    confirmacao = input("\n   Confirmar e iniciar envio? (s/n): ").strip().lower()

    if confirmacao != "s":
        print("\n   Envio cancelado.")
        exit(0)

    return {"caminho": caminho, "template": template}


# ── Main ──────────────────────────────────────────────────────────────────────

def main() -> None:
    escolhas   = menu_principal()
    contatos   = ler_contatos(escolhas["caminho"])
    template   = escolhas["template"]
    resultados = []

    if not contatos:
        print("\n❌ Nenhum contato válido encontrado. Verifique o arquivo CSV.")
        return

    # Conectar ao SMTP
    smtp = conectar_smtp()
    if not smtp:
        print("\n❌ Não foi possível conectar ao servidor de e-mail.")
        return

    print(f"\n🚀 Iniciando envio para {len(contatos)} contato(s)...\n")

    try:
        for contato in contatos:
            assunto = personalizar_mensagem(template["assunto"], contato)
            corpo   = personalizar_mensagem(template["corpo"],   contato)

            sucesso = enviar_email(smtp, contato["email"], assunto, corpo)

            resultados.append({
                "nome":   contato["nome"],
                "email":  contato["email"],
                "status": "enviado" if sucesso else "falhou",
            })

            time.sleep(CONFIG["DELAY_ENTRE_ENVIOS"])

    finally:
        smtp.quit()
        log.info("Conexão SMTP encerrada.")

    gerar_relatorio(resultados)


if __name__ == "__main__":
    os.makedirs("output", exist_ok=True)
    main()
