# Импорт встроенной библиотеки для работы веб-сервера
from http.server import BaseHTTPRequestHandler, HTTPServer

hostName = "localhost"
serverPort = 8080

HTML_FILE_PATH = "contacts.html"


class MyServer(BaseHTTPRequestHandler):
    """
    Класс для обработки входящих HTTP-запросов.
    """

    def do_GET(self):
        """Обработка GET-запросов."""
        with open(HTML_FILE_PATH, "rb") as file:
            html_content = file.read()
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(html_content)

    def do_POST(self):
        """Обработка POST-запросов."""
        # Получаем длину тела запроса, если заголовок есть
        content_length = self.headers.get("Content-Length")
        if content_length:
            body = self.rfile.read(int(content_length))
            print("Получено тело POST:", body.decode("utf-8"))
        else:
            body = b""
            print("POST-запрос без тела (Content-Length не указан)")

        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        self.wfile.write(bytes("POST-запрос обработан", "utf-8"))


if __name__ == "__main__":
    webServer = HTTPServer((hostName, serverPort), MyServer)
    print(f"Сервер запущен: http://{hostName}:{serverPort}")

    try:
        webServer.serve_forever()
    except KeyboardInterrupt:
        pass

    webServer.server_close()
    print("Сервер остановлен.")
