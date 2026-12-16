"""CLI do ARA 293."""
import json
import sys

from .core import analisar, demo, grafico_svg, texto_demo
from .server import servir


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    cmd = argv[0] if argv else "ajuda"
    if cmd in ("--version", "versao"):
        print("ara293 1.0.0")
    elif cmd == "demo":
        print(texto_demo(demo()))
    elif cmd == "analisar":
        if len(argv) < 2:
            print("uso: ara293 analisar <arquivo.json>", file=sys.stderr)
            return 2
        with open(argv[1], encoding="utf-8") as f:
            print(texto_demo(analisar(json.load(f))))
    elif cmd == "grafico":
        sys.stdout.write(grafico_svg())
    elif cmd == "serve":
        servir()
    else:
        print("ARA 293 · Hospitalidade & Acolhida\n"
              "uso: ara293 <demo|analisar arquivo.json|grafico|serve|--version>")
    return 0
