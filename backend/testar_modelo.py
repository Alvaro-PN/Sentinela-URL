# ==========================================
# SENTINELA URL
# TESTE DE CARREGAMENTO DO MODELO
# ==========================================

from pathlib import Path

import joblib
import pandas as pd
import sklearn

from backend.extrator import extrair_caracteristicas


# Localizar o arquivo do modelo
PASTA_ATUAL = Path(__file__).resolve().parent

CAMINHO_MODELO = (
    PASTA_ATUAL
    / "modelo"
    / "sentinela_url_modelo.joblib"
)


# Verificar se o arquivo existe
if not CAMINHO_MODELO.exists():
    raise FileNotFoundError(
        "Arquivo do modelo não encontrado!"
    )


# Carregar o modelo exportado
artefato = joblib.load(CAMINHO_MODELO)

modelo = artefato["modelo"]

caracteristicas_modelo = artefato["caracteristicas"]


# URL utilizada para demonstração
url_teste = "https://exemplo.com/login?user=123"


# Extrair características
dados = extrair_caracteristicas(url_teste)


# Verificar se todas as características existem
faltantes = [
    coluna
    for coluna in caracteristicas_modelo
    if coluna not in dados
]

if faltantes:
    raise ValueError(
        f"Características ausentes: {faltantes}"
    )


# Organizar os dados na ordem esperada pelo modelo
entrada = pd.DataFrame(
    [[dados[coluna] for coluna in caracteristicas_modelo]],
    columns=caracteristicas_modelo
)


# Realizar a classificação
predicao = modelo.predict(entrada)[0]

resultado = artefato["classes"][int(predicao)]


# Exibir resultados
print("================================")
print("SENTINELA URL")
print("================================")

print("\nVersão do Scikit-Learn:", sklearn.__version__)

print("\nURL analisada:")
print(url_teste)

print("\nAlgoritmo:", artefato["algoritmo"])

print("\nCaracterísticas utilizadas:", entrada.shape[1])

print("\nRESULTADO DA CLASSIFICAÇÃO:")
print(resultado)

print("\nModelo carregado e utilizado com sucesso!")