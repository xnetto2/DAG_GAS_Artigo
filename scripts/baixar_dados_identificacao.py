"""Baixa fontes públicas de identificação e registra bloqueios de acesso."""

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import requests
from bs4 import BeautifulSoup


ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "data" / "raw" / "mds_gas_povo"
URL_XLSX = "https://mds.gov.br/webarquivos/MDS/2_Acoes_e_Programas/Gas_do_Povo/municipios_em_implementacao.xlsx"
BASE_VIS = "https://visdata.mds.gov.br/vis/"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for bloco in iter(lambda: f.read(1024 * 1024), b""):
            h.update(bloco)
    return h.hexdigest()


def main() -> None:
    DEST.mkdir(parents=True, exist_ok=True)
    session = requests.Session()
    session.headers["User-Agent"] = "Pesquisa acadêmica - avaliação de políticas públicas"

    xlsx = DEST / "municipios_em_implementacao_202603.xlsx"
    if not xlsx.exists():
        r = session.get(URL_XLSX, timeout=120)
        r.raise_for_status()
        xlsx.write_bytes(r.content)

    session.get(BASE_VIS + "data3/data-explorer.php", timeout=60).raise_for_status()
    payload = {
        "q": "Gás do Povo", "cpo": "score", "cpot": "desc", "qt": 100, "p": 0,
        "str_prog": "", "str_unidade": "", "t": "", "sistemas": "", "wiki": "",
        "str_fonte": "", "fct": "programa_social_hd;fonte_cd;categoria_limp_s;unidade_cd",
        "palavras_chave": "", "olvy": 1,
    }
    busca = session.post(BASE_VIS + "tabelas/busca_metadados_mis2.php", data=payload, timeout=120)
    busca.raise_for_status()
    metadados = busca.json()
    (DEST / "visdata_busca_gas_do_povo.json").write_text(
        json.dumps(metadados, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    soup = BeautifulSoup(metadados.get("res", ""), "html.parser")
    itens = soup.select("input.chkIndicadoresVisualizacaoMultipla")
    item = next((x for x in itens if x.get("data-label") == "Programa Gás do Povo"), None)
    acesso = {"consultado_em_utc": datetime.now(timezone.utc).isoformat(), "numFound": metadados.get("numFound")}
    if item is not None:
        resposta = session.get(BASE_VIS + "data3/v.php", params=[("q[]", item.get("value"))], timeout=180)
        acesso.update({
            "status_http": resposta.status_code,
            "content_type": resposta.headers.get("content-type"),
            "mensagem": BeautifulSoup(resposta.text, "html.parser").get_text(" ", strip=True),
            "indicador": item.get("data-label"),
            "identificador_busca": item.get("id"),
        })
    (DEST / "visdata_status_acesso.json").write_text(
        json.dumps(acesso, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    manifesto = {
        "arquivo": xlsx.name, "url": URL_XLSX, "bytes": xlsx.stat().st_size,
        "sha256": sha256(xlsx), "referencia_interna": "13/03/2026 17h",
    }
    (DEST / "manifesto_identificacao.json").write_text(
        json.dumps(manifesto, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps({"xlsx": manifesto, "visdata": acesso}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
