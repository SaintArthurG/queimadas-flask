from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_URL = "https://sisfogo.sistema.gov.br/api/v1/roi/publico"


def formatar_data(data_iso):
    """Converte 'YYYY-MM-DDTHH:MM:SSZ' em 'DD/MM/YYYY'."""
    if not data_iso or len(data_iso) < 10:
        return "Não informada"
    ano, mes, dia = data_iso[:10].split("-")
    return f"{dia}/{mes}/{ano}"


def buscar_queimadas(limite=15):
    """Consulta a API pública do SISFOGO e retorna uma lista simplificada de ocorrências."""
    resposta = requests.get(API_URL, params={"page": 1, "size": limite}, timeout=15)
    resposta.raise_for_status()
    dados = resposta.json()

    total_api = dados.get("totalItens", 0)
    ocorrencias = []

    for item in dados.get("itens", []):
        local = item.get("localIncendio") or {}
        municipio = local.get("municipio") or {}
        uf = municipio.get("unidadeFederativa") or {}
        bioma = local.get("bioma") or {}
        datas = item.get("datasIncendio") or {}
        pos = item.get("informacoesPosIncendio") or {}

        area = pos.get("estimativaAreaQueimada")
        area_texto = f"{float(area):.2f} ha" if area is not None else "Não informada"

        ocorrencias.append({
            "numero_roi": item.get("numeroRoi") or "Não informado",
            "data_inicio": formatar_data(datas.get("dataInicioIncendio")),
            "estado": uf.get("siglaUnidadeFederativa") or "-",
            "municipio": municipio.get("nomeMunicipio") or "Não informado",
            "bioma": bioma.get("nomeBioma") or "Não informado",
            "area_queimada": area_texto,
            "houve_combate": "Sim" if item.get("houveCombate") else "Não",
            "status": item.get("statusRoi") or "-",
        })

    return ocorrencias, total_api


@app.route("/")
def index():
    """Exibe a página HTML básica com os dados de queimadas vindos da API."""
    limite = request.args.get("limite", default=15, type=int)
    if limite not in (10, 15, 30, 50):
        limite = 15

    erro = None
    ocorrencias = []
    total_api = 0

    try:
        ocorrencias, total_api = buscar_queimadas(limite=limite)
    except requests.RequestException as exc:
        erro = f"Não foi possível consultar a API do SISFOGO no momento: {exc}"

    com_combate = sum(1 for item in ocorrencias if item["houve_combate"] == "Sim")

    return render_template(
        "index.html",
        ocorrencias=ocorrencias,
        total_api=total_api,
        total_exibido=len(ocorrencias),
        com_combate=com_combate,
        limite=limite,
        erro=erro,
    )


if __name__ == "__main__":
    app.run()
