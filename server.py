import http.server
import socketserver
import os
from urllib.parse import urlparse, unquote

PORT = 8000

class CustomHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        url_path = urlparse(self.path).path
        
        # Decode URL path to handle Korean characters
        decoded_path = unquote(url_path)

        if decoded_path == '/':
            self.send_response(200)
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.end_headers()
            with open(os.path.join("templates", "index.html"), "rb") as f:
                self.wfile.write(f.read())
        elif decoded_path == '/piano':
            self.send_response(200)
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.end_headers()
            with open(os.path.join("templates", "piano.html"), "rb") as f:
                self.wfile.write(f.read())
        elif decoded_path == '/drum':
            self.send_response(200)
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.end_headers()
            with open(os.path.join("templates", "drum.html"), "rb") as f:
                self.wfile.write(f.read())
        elif decoded_path == '/triangle':
            self.send_response(200)
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.end_headers()
            with open(os.path.join("templates", "triangle.html"), "rb") as f:
                self.wfile.write(f.read())
        elif decoded_path.startswith('/static/'):
            # Serve static files
            # Determine content type based on file extension
            file_path = decoded_path[1:] # remove leading slash
            
            try:
                # Security check: prevent directory traversal
                if not os.path.normpath(file_path).startswith('static'):
                    self.send_error(403, "Forbidden")
                    return

                with open(file_path, "rb") as f:
                    content_type = self.guess_type(file_path)
                    self.send_response(200)
                    self.send_header("Content-type", content_type)
                    self.end_headers()
                    self.wfile.write(f.read())
            except FileNotFoundError:
                self.send_error(404, "File Not Found")
        else:
            self.send_error(404, "Not Found")

    def guess_type(self, path):
        # Basic mime type guessing
        if path.endswith(".html"):
            return "text/html; charset=utf-8"
        if path.endswith(".css"):
            return "text/css"
        if path.endswith(".js"):
            return "application/javascript"
        if path.endswith(".png"):
            return "image/png"
        if path.endswith(".svg"):
            return "image/svg+xml"
        if path.endswith(".wav"):
            return "audio/wav"
        if path.endswith(".mp3"):
            return "audio/mpeg"
        return "application/octet-stream" # Default

if __name__ == "__main__":
    current_dir = os.getcwd()
    os.chdir(current_dir) # Ensure the server runs from the correct directory

    with socketserver.TCPServer(("", PORT), CustomHandler) as httpd:
        print(f"Serving at port {PORT}")
        print(f"Open http://localhost:{PORT} in your browser")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")
            httpd.shutdown()
            httpd.server_close()
