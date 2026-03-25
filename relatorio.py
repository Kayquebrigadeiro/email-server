"""
relatorio.py — Geração de relatório de envios
"""

import csv
import os
import logging
from datetime import datetime

log = logging.getLogger(__name__)


def gerar_relatorio(resultados: list[dict]) -> None:
    """
    Recebe lista com {nome, email, status} e:
    - Imprime resumo no terminal
    - Salva CSV em output/relatorio_TIMESTAMP.csv
    """
    total    = len(resultados)
    enviados = sum(1 for r in resultados if r["status"] == "enviado")
    falhas   = total - enviados

    # ── Resumo no terminal ────────────────────────────────────────────────────
    print("\n" + "=" * 45)
    print("  📊 RELATÓRIO DE ENVIOS")
    print("=" * 45)
    print(f"  Total de contatos : {total}")
    print(f"  ✅ Enviados        : {enviados}")
    print(f"  ❌ Falhas          : {falhas}")
    print(f"  Taxa de sucesso   : {(enviados/total*100):.1f}%" if total else "  N/A")
    print("=" * 45 + "\n")

    # ── Salvar CSV ────────────────────────────────────────────────────────────
    os.makedirs("output", exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    caminho   = f"output/relatorio_{timestamp}.csv"

    try:
        with open(caminho, "w", newline="", encoding="utf-8-sig") as f:
            campos = ["nome", "email", "status"]
            writer = csv.DictWriter(f, fieldnames=campos)
            writer.writeheader()
            writer.writerows(resultados)

        log.info(f"Relatório salvo → {caminho}")

    except Exception as e:
        log.error(f"Erro ao salvar relatório: {e}")
