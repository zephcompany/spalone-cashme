"""Dicionários de tradução do site (chave = texto em inglês como está no HTML)."""
import json, os
_D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "i18n")
def _load(name):
    with open(os.path.join(_D, name), encoding="utf-8") as f:
        return json.load(f)
TABLES = {"pt": _load("pt.json"), "es": _load("es.json")}
KEEP = set(_load("keep.json"))          # marcas, siglas e códigos que não mudam
# mesma frase em inglês, tradução diferente conforme a página: (página, texto) -> tradução
CTX = {
    "pt": {("business", "Make your"): "Conquiste o seu"},
    "es": {("business", "Make your"): "Conquista tu"},
}
