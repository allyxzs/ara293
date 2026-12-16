"""Servidor local (127.0.0.1:2930), só biblioteca padrão."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import analisar, demo
from .web import PAGINA

PORTA = 2930


class Manipulador(BaseHTTPRequestHandler):
    def _json(self, status, corpo):
        dados = json.dumps(corpo, ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header("content-type", "application/json; charset=utf-8")
        self.send_header("content-length", str(len(dados)))
        self.end_headers()
        self.wfile.write(dados)

    def do_GET(self):
        if self.path == "/":
            dados = PAGINA.encode()
            self.send_response(200)
            self.send_header("content-type", "text/html; charset=utf-8")
            self.send_header("content-length", str(len(dados)))
            self.end_headers()
            self.wfile.write(dados)
        elif self.path == "/api/health":
            self._json(200, {"ok": True, "agente": "ara293", "porta": PORTA})
        elif self.path == "/api/demo":
            self._json(200, demo())
        else:
            self._json(404, {"erro": "rota não encontrada"})

    def do_POST(self):
        if self.path != "/api/analisar":
            return self._json(404, {"erro": "rota não encontrada"})
        tamanho = int(self.headers.get("content-length", 0))
        if tamanho > 1_000_000:
            return self._json(413, {"erro": "corpo grande demais"})
        try:
            entrada = json.loads(self.rfile.read(tamanho) or b"{}")
            self._json(200, analisar(entrada))
        except (ValueError, KeyError, TypeError) as e:
            self._json(400, {"erro": str(e)})

    def log_message(self, *args):
        pass


def criar_servidor(porta=PORTA):
    return ThreadingHTTPServer(("127.0.0.1", porta), Manipulador)


def servir():
    print(f"ARA 293 · Hospitalidade & Acolhida em http://127.0.0.1:{PORTA}")
    criar_servidor().serve_forever()
