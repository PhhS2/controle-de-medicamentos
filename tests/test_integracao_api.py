import json
from unittest.mock import MagicMock, patch

import pytest

from src.api_medicamentos import ErroAPI, buscar_informacoes, formatar_resultado

RESPOSTA_OPENFDA_VALIDA = {
    "results": [
        {
            "openfda": {
                "generic_name": ["LOSARTAN POTASSIUM"],
                "brand_name": ["COZAAR"],
                "manufacturer_name": ["Merck Sharp & Dohme LLC"],
                "route": ["ORAL"],
            },
            "warnings": [
                "Fetal toxicity: When pregnancy is detected, discontinue losartan "
                "as soon as possible."
            ],
        }
    ]
}

RESPOSTA_OPENFDA_VAZIA = {"results": []}


def _mock_urlopen(payload: dict):
    mock_response = MagicMock()
    mock_response.read.return_value = json.dumps(payload).encode("utf-8")
    mock_response.__enter__ = lambda s: s
    mock_response.__exit__ = MagicMock(return_value=False)
    return mock_response


@patch("src.api_medicamentos.urllib.request.urlopen")
def test_buscar_medicamento_encontrado(mock_urlopen):
    mock_urlopen.return_value = _mock_urlopen(RESPOSTA_OPENFDA_VALIDA)
    resultado = buscar_informacoes("losartan")
    assert resultado["encontrado"] is True
    assert "LOSARTAN POTASSIUM" in resultado["nome_generico"]
    assert "COZAAR" in resultado["nome_comercial"]
    assert "Merck Sharp & Dohme LLC" in resultado["fabricante"]
    assert "ORAL" in resultado["via_administracao"]
    assert len(resultado["advertencias"]) > 0


@patch("src.api_medicamentos.urllib.request.urlopen")
def test_buscar_medicamento_nao_encontrado(mock_urlopen):
    mock_urlopen.return_value = _mock_urlopen(RESPOSTA_OPENFDA_VAZIA)
    resultado = buscar_informacoes("xyz_medicamento_inexistente")
    assert resultado["encontrado"] is False
    assert resultado["nome_generico"] == []
    assert resultado["nome_comercial"] == []


@patch("src.api_medicamentos.urllib.request.urlopen")
def test_buscar_retorna_404_como_nao_encontrado(mock_urlopen):
    import urllib.error
    mock_urlopen.side_effect = urllib.error.HTTPError(
        url="", code=404, msg="Not Found", hdrs={}, fp=None
    )
    resultado = buscar_informacoes("medicamento_raro")
    assert resultado["encontrado"] is False


@patch("src.api_medicamentos.urllib.request.urlopen")
def test_erro_de_conexao_levanta_erro_api(mock_urlopen):
    import urllib.error
    mock_urlopen.side_effect = urllib.error.URLError("Name or service not known")
    with pytest.raises(ErroAPI, match="Falha de conexão"):
        buscar_informacoes("losartan")


@patch("src.api_medicamentos.urllib.request.urlopen")
def test_erro_http_500_levanta_erro_api(mock_urlopen):
    import urllib.error
    mock_urlopen.side_effect = urllib.error.HTTPError(
        url="", code=500, msg="Internal Server Error", hdrs={}, fp=None
    )
    with pytest.raises(ErroAPI, match="Erro HTTP"):
        buscar_informacoes("losartan")


@patch("src.api_medicamentos.urllib.request.urlopen")
def test_resposta_json_invalida_levanta_erro_api(mock_urlopen):
    mock_response = MagicMock()
    mock_response.read.return_value = b"isso nao e json {"
    mock_response.__enter__ = lambda s: s
    mock_response.__exit__ = MagicMock(return_value=False)
    mock_urlopen.return_value = mock_response
    with pytest.raises(ErroAPI, match="Resposta inválida"):
        buscar_informacoes("losartan")


def test_buscar_nome_vazio_levanta_value_error():
    with pytest.raises(ValueError, match="vazio"):
        buscar_informacoes("")


def test_buscar_nome_so_espacos_levanta_value_error():
    with pytest.raises(ValueError, match="vazio"):
        buscar_informacoes("   ")


@patch("src.api_medicamentos.urllib.request.urlopen")
def test_formatar_resultado_encontrado(mock_urlopen):
    mock_urlopen.return_value = _mock_urlopen(RESPOSTA_OPENFDA_VALIDA)
    info = buscar_informacoes("losartan")
    texto = formatar_resultado("losartan", info)
    assert "LOSARTAN" in texto.upper()
    assert "COZAAR" in texto
    assert "ORAL" in texto
    assert "OpenFDA" in texto


def test_formatar_resultado_nao_encontrado():
    from src.api_medicamentos import _resultado_vazio
    info = _resultado_vazio()
    texto = formatar_resultado("xyz", info)
    assert "Nenhuma informação" in texto


@patch("src.api_medicamentos.urllib.request.urlopen")
def test_advertencias_truncadas_em_300_chars(mock_urlopen):
    resposta = {
        "results": [{
            "openfda": {"generic_name": ["TESTE"]},
            "warnings": ["A" * 500],
        }]
    }
    mock_urlopen.return_value = _mock_urlopen(resposta)
    info = buscar_informacoes("teste")
    assert len(info["advertencias"]) <= 304
    assert info["advertencias"].endswith("...")
