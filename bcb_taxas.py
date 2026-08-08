"""
bcb_taxas.py

Consulta as principais taxas e índices financeiros do Brasil (Selic, CDI, IPCA,
INPC, IGP-M, Poupança, Dólar) usando a API de Séries Temporais do Banco Central
do Brasil (SGS/BCB).

API oficial: https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados
Documentação: https://dadosabertos.bcb.gov.br/dataset/20542-taxa-selic-diaria
"""

import json
import time
import urllib.error
import urllib.request

# ATENÇÃO: "IPCA-15 (aprox. IPCA-E)" usa a série do IPCA-15 (código 7478) como estimativa.
# O IPCA-E "oficial" usado em correção monetária judicial NÃO tem série própria no SGS/BCB;
# ele é calculado pelo IBGE com metodologia específica (prévia mensal, base diferente do IPCA cheio).
# Para cálculo judicial real (ex: ressarcimento ao erário, ações de improbidade), NÃO usar este
# valor como substituto oficial — consultar SIDRA/IBGE ou calculadoras homologadas (ex: CJF).
SERIES = {
    "Selic Meta": 432,
    "Selic Diaria": 11,
    "CDI": 12,
    "IPCA": 433,
    "IPCA-15 (aprox. IPCA-E)": 7478,
    "INPC": 188,
    "IGP-M": 189,
    "Poupanca": 195,
    "Dolar Venda": 1,
    "Dolar Compra": 10813,
}


def buscar_taxa(codigo_serie, quantidade=1, tentativas=3, timeout=15):
    """Busca os últimos N valores de uma série do SGS/BCB, com retry exponencial.

    Args:
        codigo_serie: código numérico da série no SGS/BCB.
        quantidade: quantidade de valores mais recentes a buscar.
        tentativas: número máximo de tentativas em caso de falha de rede.
        timeout: timeout (segundos) por tentativa de requisição.

    Returns:
        Lista de dicts no formato [{"data": "DD/MM/AAAA", "valor": "X.XX"}, ...]

    Raises:
        urllib.error.URLError, TimeoutError, ConnectionError: se todas as
        tentativas de requisição falharem.
    """
    url = (
        f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo_serie}"
        f"/dados/ultimos/{quantidade}?formato=json"
    )
    for tentativa in range(1, tentativas + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=timeout) as resposta:
                return json.loads(resposta.read().decode("utf-8"))
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            if tentativa == tentativas:
                raise  # esgotou as tentativas, propaga o erro pra quem chamou
            time.sleep(2 * tentativa)  # espera 2s, depois 4s, antes de tentar de novo


def main():
    for nome, codigo in SERIES.items():
        try:
            dados = buscar_taxa(codigo)
            print(f"{nome}: {dados}")
        except (
            urllib.error.URLError,
            TimeoutError,
            ConnectionError,
            KeyError,
            ValueError,
            json.JSONDecodeError,
        ) as e:
            print(f"{nome}: ERRO após tentativas - {e}")


if __name__ == "__main__":
    main()
