# ==========================================
# SENTINELA URL
# BACKEND - API FLASK
# ==========================================

from pathlib import Path
from urllib.parse import urlsplit

import joblib
import pandas as pd

from flask import Flask, request, jsonify
from flask_cors import CORS

from backend.extrator import extrair_caracteristicas


# ==========================================
# 1. CONFIGURAÇÃO DA APLICAÇÃO
# ==========================================

app = Flask(__name__)

CORS(
    app,
    origins=[
        "http://localhost:5500",
        "http://127.0.0.1:5500"
    ]
)


# ==========================================
# 2. CARREGAMENTO DO MODELO
# ==========================================

PASTA_ATUAL = Path(__file__).resolve().parent

CAMINHO_MODELO = (
    PASTA_ATUAL
    / "modelo"
    / "sentinela_url_modelo.joblib"
)

if not CAMINHO_MODELO.exists():
    raise FileNotFoundError(
        "Arquivo do modelo não encontrado."
    )

artefato = joblib.load(CAMINHO_MODELO)

modelo = artefato["modelo"]

caracteristicas_modelo = artefato["caracteristicas"]

classes = artefato["classes"]


# ==========================================
# 3. ROTA INICIAL
# ==========================================

@app.route("/", methods=["GET"])
def inicio():

    return jsonify({
        "mensagem": "Sentinela URL API funcionando!",
        "versao": "1.0"
    })


# ==========================================
# 4. ROTA DE CLASSIFICAÇÃO
# ==========================================

@app.route("/prever", methods=["POST"])
def prever():

    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({
            "erro": "Envie os dados no formato JSON."
        }), 400

    url = dados.get("url")

    if not isinstance(url, str):
        return jsonify({
            "erro": "Informe uma URL válida."
        }), 400

    url = url.strip()

    if not url or len(url) > 2048:
        return jsonify({
            "erro": "A URL está vazia ou excede o tamanho permitido."
        }), 400

    if any(ord(caractere) < 32 for caractere in url):
        return jsonify({
            "erro": "A URL contém caracteres inválidos."
        }), 400

    try:
        partes = urlsplit(url)

        if partes.scheme.lower() not in ("http", "https"):
            raise ValueError("Esquema inválido.")

        if not partes.hostname:
            raise ValueError("Domínio não informado.")

        # Verificar se a porta possui formato válido
        _ = partes.port

    except ValueError:
        return jsonify({
            "erro": "Informe uma URL completa começando com http:// ou https://."
        }), 400

    try:

        # Extrair as características da URL
        dados_extraidos = extrair_caracteristicas(url)

        # Organizar os dados na ordem esperada pelo modelo
        entrada = pd.DataFrame(
            [[
                dados_extraidos[coluna]
                for coluna in caracteristicas_modelo
            ]],
            columns=caracteristicas_modelo
        )

        # Realizar a classificação
        predicao = int(modelo.predict(entrada)[0])

        resultado = classes[predicao]

        return jsonify({
            "url": url,
            "classe": predicao,
            "resultado": resultado,
            "mensagem": "Classificação realizada com sucesso."
        }), 200

    except Exception:
        app.logger.exception(
            "Erro durante a classificação da URL."
        )

        return jsonify({
            "erro": "Não foi possível realizar a classificação."
        }), 500


# ==========================================
# 5. EXECUÇÃO DA APLICAÇÃO
# ==========================================

if __name__ == "__main__":

    print("================================")
    print("SENTINELA URL")
    print("================================")

    print("Modelo carregado:", artefato["algoritmo"])

    print(
        "Características:",
        len(caracteristicas_modelo)
    )

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True,
        use_reloader=False
    )