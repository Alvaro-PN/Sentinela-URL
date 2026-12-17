# ==========================================
# SENTINELA URL
# TESTES AUTOMATIZADOS COM PYTEST
# ==========================================

from pathlib import Path

import joblib
import pandas as pd
import pytest

from sklearn.metrics import (
    precision_score,
    recall_score,
    f1_score
)


# ==========================================
# 1. LOCALIZAÇÃO DOS ARQUIVOS
# ==========================================

PASTA_PROJETO = Path(__file__).resolve().parents[1]

CAMINHO_MODELO = (
    PASTA_PROJETO
    / "backend"
    / "modelo"
    / "sentinela_url_modelo.joblib"
)

CAMINHO_BENCHMARK = (
    PASTA_PROJETO
    / "tests"
    / "sentinela_url_benchmark.csv"
)


# ==========================================
# 2. LIMITES MÍNIMOS DE DESEMPENHO
# ==========================================

PRECISAO_MINIMA = 0.99

RECALL_MINIMO = 0.98

F1_MINIMO = 0.985


# ==========================================
# 3. CARREGAMENTO DO MODELO
# ==========================================

@pytest.fixture(scope="session")
def artefato_modelo():

    assert CAMINHO_MODELO.exists(), (
        "Arquivo do modelo não encontrado."
    )

    artefato = joblib.load(CAMINHO_MODELO)

    assert "modelo" in artefato

    assert "caracteristicas" in artefato

    return artefato


# ==========================================
# 4. CARREGAMENTO DO BENCHMARK
# ==========================================

@pytest.fixture(scope="session")
def benchmark():

    assert CAMINHO_BENCHMARK.exists(), (
        "Arquivo de benchmark não encontrado."
    )

    dados = pd.read_csv(CAMINHO_BENCHMARK)

    assert "label" in dados.columns, (
        "Coluna label não encontrada."
    )

    assert len(dados) > 0, (
        "Benchmark vazio."
    )

    return dados


# ==========================================
# 5. EXECUÇÃO DAS PREVISÕES
# ==========================================

@pytest.fixture(scope="session")
def avaliacao(artefato_modelo, benchmark):

    modelo = artefato_modelo["modelo"]

    caracteristicas = artefato_modelo["caracteristicas"]

    # Verificar se todas as características existem
    faltantes = [
        coluna
        for coluna in caracteristicas
        if coluna not in benchmark.columns
    ]

    assert not faltantes, (
        f"Características ausentes: {faltantes}"
    )

    # Separar entradas e classes reais
    X = benchmark[caracteristicas]

    y_real = benchmark["label"].astype(int)

    # Realizar as previsões
    y_predito = modelo.predict(X)

    # Calcular as métricas para a classe phishing (0)
    precisao = precision_score(
        y_real,
        y_predito,
        pos_label=0,
        zero_division=0
    )

    recall = recall_score(
        y_real,
        y_predito,
        pos_label=0,
        zero_division=0
    )

    f1 = f1_score(
        y_real,
        y_predito,
        pos_label=0,
        zero_division=0
    )

    return {
        "precision": precisao,
        "recall": recall,
        "f1": f1,
        "predicoes": y_predito
    }


# ==========================================
# 6. TESTES DE FUNCIONAMENTO
# ==========================================

def test_modelo_carregado(artefato_modelo):

    assert artefato_modelo["modelo"] is not None


def test_modelo_retorna_classes_validas(avaliacao):

    classes_validas = {0, 1}

    classes_obtidas = set(
        avaliacao["predicoes"]
    )

    assert classes_obtidas.issubset(classes_validas)


# ==========================================
# 7. TESTES DE DESEMPENHO
# ==========================================

def test_precisao_minima(avaliacao):

    assert avaliacao["precision"] >= PRECISAO_MINIMA, (
        f"Precisão abaixo do limite: "
        f"{avaliacao['precision']:.4f}"
    )


def test_recall_minimo(avaliacao):

    assert avaliacao["recall"] >= RECALL_MINIMO, (
        f"Recall abaixo do limite: "
        f"{avaliacao['recall']:.4f}"
    )


def test_f1_minimo(avaliacao):

    assert avaliacao["f1"] >= F1_MINIMO, (
        f"F1-score abaixo do limite: "
        f"{avaliacao['f1']:.4f}"
    )