import http.server
import socketserver
from pathlib import Path

PORT = 5002

class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        print(f"Request path: {self.path}")
        if self.path == '/queen' or self.path == '/':
            html_file = Path('extracted_files_4/queen_improved.html')
            if html_file.exists():
                with open(html_file, 'rb') as f:
                    content = f.read()
                self.send_response(200)
                self.send_header('Content-type', 'text/html')
                self.end_headers()
                self.wfile.write(content)
                print(f"Served {html_file}")
                return
        self.send_error(404)

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"Server running at http://127.0.0.1:{PORT}/queen")
    httpd.serve_forever()
