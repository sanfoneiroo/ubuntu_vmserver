from http.server import BaseHTTPRequestHandler, HTTPServer
import urllib.parse
import os
from datetime import datetime

class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Página principal
        if self.path == "/" or self.path == "/index.html":
            self.send_response(200)
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.end_headers()
            with open("index.html", "rb") as f:
                self.wfile.write(f.read())

        # Área de downloads e mensagens
        elif self.path.startswith("/docs/"):
            self.list_or_serve("docs")
        elif self.path.startswith("/msg/"):
            self.list_or_serve("msg")
        else:
            self.send_error(404, "Página não encontrada")

    # Listar diretórios ou servir arquivos
    def list_or_serve(self, base_dir):
        file_path = self.path.lstrip("/")
        if os.path.isdir(file_path):
            self.send_response(200)
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.end_headers()

            files = os.listdir(file_path)
            self.wfile.write(f"<h2>Conteúdo de /{file_path}</h2>".encode("utf-8"))
            self.wfile.write(b"<ul>")
            for f in files:
                href = urllib.parse.quote(f"{self.path}{f}")
                self.wfile.write(f'<li><a href="{href}">{f}</a></li>'.encode("utf-8"))
            self.wfile.write(b"</ul>")
            self.wfile.write(b'<p><a href="/">Voltar</a></p>')
        elif os.path.isfile(file_path):
            self.send_response(200)
            self.send_header("Content-type", "text/plain; charset=utf-8")
            self.end_headers()
            with open(file_path, "rb") as f:
                self.wfile.write(f.read())
        else:
            self.send_error(404, "Arquivo ou diretório não encontrado")

    def do_POST(self):
        if self.path == "/upload":
            content_length = int(self.headers["Content-Length"])
            post_data = self.rfile.read(content_length)
            parsed = urllib.parse.parse_qs(post_data.decode("utf-8"))
            mensagem = parsed.get("mensagem", [""])[0]

            # Garante que os diretórios existam e sejam abertos
            os.makedirs("msg", exist_ok=True)
            os.makedirs("docs", exist_ok=True)
            os.chmod("msg", 0o777)
            os.chmod("docs", 0o777)

            # Cria arquivo com nome baseado na hora
            timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
            filename = f"msg/mensagem_{timestamp}.txt"

            with open(filename, "w", encoding="utf-8") as f:
                f.write(f"Data/hora: {datetime.now()}\n")
                f.write("-" * 40 + "\n")
                f.write(mensagem + "\n")

            # Torna o arquivo legível por todos
            os.chmod(filename, 0o666)

            # Responde ao navegador
            self.send_response(200)
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.end_headers()
            resposta = f"""
            <h2>Mensagem recebida e salva!</h2>
            <p>Arquivo criado: <b>{filename}</b></p>
            <p><a href="/">Voltar</a></p>
            """
            self.wfile.write(resposta.encode("utf-8"))
        else:
            self.send_error(404, "Rota não encontrada")


if __name__ == "__main__":
    os.makedirs("docs", exist_ok=True)
    os.makedirs("msg", exist_ok=True)
    os.chmod("docs", 0o777)
    os.chmod("msg", 0o777)

    server_address = ("0.0.0.0", 80)
    httpd = HTTPServer(server_address, SimpleHandler)
    print("Servidor rodando em http://0.0.0.0:80 ...")
    httpd.serve_forever()