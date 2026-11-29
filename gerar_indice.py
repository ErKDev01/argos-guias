"""Atualiza indice.json com todos os guias da pasta guias/ (rode depois de adicionar ou mudar um guia)."""
import hashlib
import json
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
indice_antigo = {}
if (RAIZ / "indice.json").is_file():
    indice_antigo = json.loads((RAIZ / "indice.json").read_text(encoding="utf-8")).get("guias", {})

guias = {}
for arq in sorted((RAIZ / "guias").glob("*.json")):
    dados = arq.read_bytes()
    jogo = json.loads(dados)["jogo"]
    appid = str(jogo["steam_appid"])
    assert arq.stem == appid, f"{arq.name}: o nome do arquivo deve ser o steam_appid ({appid}.json)"
    sha = hashlib.sha256(dados).hexdigest()
    antigo = indice_antigo.get(appid, {})
    guias[appid] = {
        "nome": jogo["nome"],
        "arquivo": f"guias/{arq.name}",
        "sha256": sha,
        # só muda a data quando o guia muda de verdade
        "atualizado": antigo.get("atualizado") if antigo.get("sha256") == sha else date.today().isoformat(),
    }

(RAIZ / "indice.json").write_text(json.dumps({"versao": 1, "guias": guias}, indent=2, ensure_ascii=False) + "\n",
                                  encoding="utf-8")
print(f"{len(guias)} guia(s) no índice")
