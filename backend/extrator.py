# ==========================================
# SENTINELA URL
# EXTRATOR DE CARACTERÍSTICAS
# ==========================================

import re
import ipaddress

from urllib.parse import urlparse


# Palavras potencialmente suspeitas
PALAVRAS_SUSPEITAS = [
    "login",
    "verify",
    "account",
    "update",
    "secure",
    "banking",
    "password",
    "signin",
    "confirm",
    "wallet",
    "billing",
    "payment",
    "auth",
    "recovery",
    "webscr",
    "validation"
]


def extrair_caracteristicas(url):

    # Preparar a URL
    url = str(url).strip()

    if "://" not in url:
        url_para_analise = "//" + url
    else:
        url_para_analise = url

    # Separar os componentes da URL
    partes = urlparse(url_para_analise)

    hostname = partes.hostname or ""
    caminho = partes.path or ""
    consulta = partes.query or ""
    fragmento = partes.fragment or ""

    url_minuscula = url.lower()

    # Quantidade de números e letras
    quantidade_digitos = sum(
        c.isdigit() for c in url
    )

    quantidade_letras = sum(
        c.isalpha() for c in url
    )

    # Verificar se o domínio é um endereço IP
    try:
        ipaddress.ip_address(hostname)
        possui_ip = 1
    except ValueError:
        possui_ip = 0

    # Verificar presença de porta
    try:
        possui_porta = int(
            partes.port is not None
        )
    except ValueError:
        possui_porta = 0

    # Identificar palavras suspeitas
    quantidade_palavras_suspeitas = sum(
        palavra in url_minuscula
        for palavra in PALAVRAS_SUSPEITAS
    )

    # Quantidade de parâmetros
    quantidade_parametros = (
        len(consulta.split("&"))
        if consulta else 0
    )

    # Quantidade de subdomínios
    quantidade_subdominios = max(
        len(hostname.split(".")) - 2,
        0
    )

    # Evitar divisão por zero
    comprimento = max(len(url), 1)

    # Características numéricas
    caracteristicas = {

        "url_length": len(url),

        "hostname_length": len(hostname),

        "path_length": len(caminho),

        "query_length": len(consulta),

        "fragment_length": len(fragmento),

        "num_dots_url": url.count("."),

        "num_dots_host": hostname.count("."),

        "num_hyphens": url.count("-"),

        "num_underscores": url.count("_"),

        "num_at": url.count("@"),

        "num_question": url.count("?"),

        "num_equal": url.count("="),

        "num_ampersand": url.count("&"),

        "num_percent": url.count("%"),

        "num_digits": quantidade_digitos,

        "digit_ratio": quantidade_digitos / comprimento,

        "num_letters": quantidade_letras,

        "letter_ratio": quantidade_letras / comprimento,

        "num_special_chars": sum(
            not c.isalnum() for c in url
        ),

        "has_https": int(
            partes.scheme.lower() == "https"
        ),

        "has_http": int(
            partes.scheme.lower() == "http"
        ),

        "host_is_ip": possui_ip,

        "subdomain_count": quantidade_subdominios,

        "path_depth": len([
            parte for parte in caminho.split("/")
            if parte
        ]),

        "query_param_count": quantidade_parametros,

        "has_port": possui_porta,

        "has_punycode": int(
            "xn--" in hostname.lower()
        ),

        "has_suspicious_keyword": int(
            quantidade_palavras_suspeitas > 0
        ),

        "suspicious_keyword_count": quantidade_palavras_suspeitas
    }

    return caracteristicas