# bcb-taxas-financeiras

<img src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/python/python-original.svg" width="60" align="right" alt="Python" />

Script em Python para consultar as principais taxas e índices financeiros do Brasil diretamente na API de **Séries Temporais do Banco Central do Brasil (SGS/BCB)** — sem dependências externas, apenas a biblioteca padrão do Python.

[![Python](https://img.shields.io/badge/Python-3.7%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Dependências](https://img.shields.io/badge/Depend%C3%AAncias-nenhuma-4c1)](#requisitos)
[![Licença](https://img.shields.io/badge/Licen%C3%A7a-MIT-yellow)](LICENSE)
[![Versão](https://img.shields.io/badge/Vers%C3%A3o-1.0-blue)]()

## O que ele faz

Consulta o valor mais recente das seguintes séries:

| Nome | Código SGS | Descrição |
|---|---|---|
| Selic Meta | 432 | Meta da taxa Selic definida pelo Copom |
| Selic Diária | 11 | Taxa Selic efetiva diária |
| CDI | 12 | Certificado de Depósito Interbancário |
| IPCA | 433 | Índice de Preços ao Consumidor Amplo |
| IPCA-15 (aprox. IPCA-E) | 7478 | Prévia do IPCA — usada aqui como aproximação do IPCA-E |
| INPC | 188 | Índice Nacional de Preços ao Consumidor |
| IGP-M | 189 | Índice Geral de Preços - Mercado |
| Poupança | 195 | Rendimento mensal da poupança |
| Dólar Venda | 1 | Cotação de venda PTAX |
| Dólar Compra | 10813 | Cotação de compra PTAX |

## ⚠️ Aviso importante sobre o IPCA-E

O **IPCA-E oficial**, usado em correção monetária judicial (ex.: ações de improbidade administrativa, ressarcimento ao erário), **não possui série própria no SGS/BCB**. Ele é calculado pelo IBGE com metodologia específica (prévia mensal, base diferente do IPCA cheio).

Este script usa o **IPCA-15** (código 7478) apenas como aproximação. **Não utilize esse valor como substituto oficial em cálculos judiciais** — consulte o [SIDRA/IBGE](https://sidra.ibge.gov.br/) ou calculadoras homologadas, como a do [CJF](https://www.cjf.jus.br/).

## Requisitos

- Python 3.7+
- Nenhuma dependência externa (usa apenas `json`, `time` e `urllib` da biblioteca padrão)

## Como usar

```bash
python3 bcb_taxas.py
```

Saída esperada (exemplo):

```
Selic Meta: [{'data': '01/08/2026', 'valor': '15.00'}]
Selic Diaria: [{'data': '07/08/2026', 'valor': '15.00'}]
CDI: [{'data': '07/08/2026', 'valor': '14.90'}]
...
```

### Usando como módulo

```python
from bcb_taxas import buscar_taxa, SERIES

dados = buscar_taxa(SERIES["CDI"], quantidade=5)  # últimos 5 valores
print(dados)
```

## Características

- **Retry automático**: em caso de falha de rede, tenta novamente com backoff exponencial (2s, 4s, ...) até o número de tentativas configurado.
- **Tratamento de erros**: cada série é consultada de forma isolada, então falha em uma não interrompe as demais.
- **Sem dependências externas**: fácil de rodar em qualquer ambiente com Python.

## Fonte dos dados

[API de Dados Abertos do Banco Central do Brasil (SGS)](https://dadosabertos.bcb.gov.br/) — dados públicos e gratuitos.

## Como a URL da API é montada

```python
url = f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo_serie}/dados/ultimos/{quantidade}?formato=json"
```

O SGS (Sistema Gerenciador de Séries Temporais) do Banco Central expõe cada indicador como uma **série numerada**. A URL é montada em partes:

| Parte | O que é | Exemplo |
|---|---|---|
| `https://api.bcb.gov.br/dados/serie/bcdata.sgs.` | Endpoint fixo do SGS | — |
| `{codigo_serie}` | Código numérico da série, definido no dicionário `SERIES` | `12` (CDI) |
| `/dados/ultimos/{quantidade}` | Filtro de quantidade — pega os N valores mais recentes | `/dados/ultimos/1` |
| `?formato=json` | Formato de resposta (também aceita `csv` e `xml`) | — |

Com `codigo_serie=12` e `quantidade=1`, a URL final fica:

```
https://api.bcb.gov.br/dados/serie/bcdata.sgs.12/dados/ultimos/1?formato=json
```

E a resposta da API é uma lista de dicts com `data` e `valor`:

```json
[{"data": "07/08/2026", "valor": "14.90"}]
```

Cada nome em `SERIES` (ex.: `"CDI": 12`) mapeia para esse `codigo_serie`. Para descobrir o código de outros indicadores, use o [catálogo de séries do SGS](https://www3.bcb.gov.br/sgspub/localizarseries/localizarSeries.do?method=prepararTelaLocalizarSeries) — basta buscar pelo nome do indicador e o código aparece na URL de cada série.

> **Nota:** essa mesma URL também aceita outros filtros de período, como `/dados?dataInicial=DD/MM/AAAA&dataFinal=DD/MM/AAAA` no lugar de `/dados/ultimos/{quantidade}`, caso você queira buscar uma série histórica em vez do valor mais recente.

## Licença

Este projeto está licenciado sob a licença MIT — veja o arquivo [LICENSE](LICENSE) para detalhes.

## ✒️ Autores

| Autor | Papel |
|---|---|
| [Alexandre Mitsuru Nikaitow](https://github.com/alemiti7) | Desenvolvimento Inicial |

Para bugs e sugestões: [alemiti@gmail.com](mailto:alemiti@gmail.com)
