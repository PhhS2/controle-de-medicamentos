import json
import urllib.error
import urllib.parse
import urllib.request

OPENFDA_URL = "https://api.fda.gov/drug/label.json"
TIMEOUT_SEGUNDOS = 8


class ErroAPI(Exception):
    """Erro genérico ao se comunicar com a OpenFDA."""


def buscar_informacoes(nome: str) -> dict:
    nome = nome.strip()
    if not nome:
        raise ValueError("O nome do medicamento não pode ser vazio.")

    query = urllib.parse.quote(nome)
    url = f"{OPENFDA_URL}?search=openfda.generic_name:{query}&limit=1"

    try:
        req = urllib.request.Request(
            url,
            headers={"User-Agent": "med-control/1.0 (github.com/PhhS2/med-control)"},
        )
        with urllib.request.urlopen(req, timeout=TIMEOUT_SEGUNDOS) as response:
            data = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return _resultado_vazio()
        raise ErroAPI(f"Erro HTTP ao consultar OpenFDA: {e.code} {e.reason}") from e
    except urllib.error.URLError as e:
        raise ErroAPI(f"Falha de conexão com OpenFDA: {e.reason}") from e
    except (json.JSONDecodeError, KeyError) as e:
        raise ErroAPI(f"Resposta inválida da OpenFDA: {e}") from e

    results = data.get("results", [])
    if not results:
        return _resultado_vazio()

    item = results[0]
    openfda = item.get("openfda", {})

    advertencias_raw = item.get("warnings", item.get("warnings_and_cautions", []))
    if advertencias_raw:
        advertencias = advertencias_raw[0][:300].strip()
        if len(advertencias_raw[0]) > 300:
            advertencias += "..."
    else:
        advertencias = "Não informado."

    return {
        "nome_generico": openfda.get("generic_name", ["Não informado"]),
        "nome_comercial": openfda.get("brand_name", ["Não informado"]),
        "fabricante": openfda.get("manufacturer_name", ["Não informado"]),
        "via_administracao": openfda.get("route", ["Não informado"]),
        "advertencias": advertencias,
        "encontrado": True,
    }


def _resultado_vazio() -> dict:
    return {
        "nome_generico": [],
        "nome_comercial": [],
        "fabricante": [],
        "via_administracao": [],
        "advertencias": "",
        "encontrado": False,
    }


def formatar_resultado(nome_buscado: str, info: dict) -> str:
    sep = "-" * 50
    if not info["encontrado"]:
        return (
            f"\n{sep}\n"
            f"  CONSULTA: {nome_buscado.upper()}\n"
            f"{sep}\n"
            f" Nenhuma informação encontrada na OpenFDA.\n"
            f"  Verifique o nome ou tente o nome genérico.\n"
        )

    def join(lst: list) -> str:
        return ", ".join(lst) if lst else "Não informado"

    return (
        f"\n{sep}\n"
        f"INFORMAÇÕES: {nome_buscado.upper()}\n"
        f"  Fonte: OpenFDA (FDA dos EUA)\n"
        f"{sep}\n"
        f"  Nome genérico  : {join(info['nome_generico'])}\n"
        f"  Nome comercial : {join(info['nome_comercial'])}\n"
        f"  Fabricante     : {join(info['fabricante'])}\n"
        f"  Via            : {join(info['via_administracao'])}\n"
        f"{sep}\n"
        f"Advertências:\n"
        f"  {info['advertencias']}\n"
    )
