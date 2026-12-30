#!/usr/bin/env python3
"""Cria um incidente de teste na PDI do ServiceNow pela Table API.

Uso:
    cp .env.example .env   # preencher com os dados do laboratorio
    set -a; . ./.env; set +a
    python3 scripts/teste-incidente.py

Usa apenas a biblioteca padrao do Python. Nenhuma credencial fica no codigo.
"""

import base64
import json
import os
import sys
import urllib.request


def exigir_env(nome):
    valor = os.environ.get(nome, "").strip()
    if not valor:
        sys.exit(f"Variavel {nome} nao definida. Preencha o .env a partir do .env.example.")
    return valor


def main():
    instancia = exigir_env("SN_INSTANCE_URL").rstrip("/")
    usuario = exigir_env("SN_USER")
    senha = exigir_env("SN_PASSWORD")

    payload = {
        "short_description": "[LAB] Falha simulada para teste de auto-healing",
        "description": "Incidente criado pelo laboratorio ServiceNow + AWX. Dado inventado, sem relacao com ambiente real.",
        "urgency": "2",
        "impact": "2",
    }

    requisicao = urllib.request.Request(
        f"{instancia}/api/now/table/incident",
        data=json.dumps(payload).encode("utf-8"),
        method="POST",
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
            "Authorization": "Basic " + base64.b64encode(f"{usuario}:{senha}".encode()).decode(),
        },
    )

    try:
        with urllib.request.urlopen(requisicao, timeout=30) as resposta:
            corpo = json.loads(resposta.read().decode("utf-8"))
    except urllib.error.HTTPError as erro:
        sys.exit(f"ServiceNow respondeu HTTP {erro.code}. Confira URL, usuario e senha da PDI.")
    except urllib.error.URLError as erro:
        sys.exit(f"Sem conexao com a instancia: {erro.reason}")

    registro = corpo.get("result", {})
    print(f"Incidente criado: {registro.get('number')}")
    print(f"sys_id: {registro.get('sys_id')}")
    print("Guarde o sys_id: ele e a entrada do Job Template no AWX.")


if __name__ == "__main__":
    main()
