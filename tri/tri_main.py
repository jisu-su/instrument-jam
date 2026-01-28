
import http.server
import socketserver
import os

PORT = 8000

class MyHttpRequestHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.path = 'tri_index.html'
        elif self.path == '/triangle':
            self.path = 'tri_triangle.html'
        
        # 기본 SimpleHTTPRequestHandler 동작으로 파일 제공
        return http.server.SimpleHTTPRequestHandler.do_GET(self)

Handler = MyHttpRequestHandler

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print("serving at port", PORT)
    print("Go to http://localhost:8000")
    httpd.serve_forever()
