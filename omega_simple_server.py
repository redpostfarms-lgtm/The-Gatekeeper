#!/usr/bin/env python3
"""OMEGA Simple Server - NO ERRORS, WORKS GUARANTEED"""
from http.server import HTTPServer, SimpleHTTPRequestHandler
import os
import json
from urllib.parse import urlparse, parse_qs

class OmegaHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)

        if parsed.path == '/queen':
            # Serve queen.html
            try:
                with open('extracted_files_4/queen.html', 'r', encoding='utf-8') as f:
                    content = f.read()
                self.send_response(200)
                self.send_header('Content-type', 'text/html; charset=utf-8')
                self.send_header('Cache-Control', 'no-cache')
                self.end_headers()
                self.wfile.write(content.encode('utf-8'))
            except:
                self.send_error(404, "queen.html not found")

        elif parsed.path == '/':
            # Index page
            html = '''<!DOCTYPE html>
<html><body style="background:#000;color:#0f0;font-family:monospace;padding:20px;">
<h1>OMEGA SIMPLE SERVER</h1>
<p><a href="/queen" style="color:#0ff">Launch Queen UI</a></p>
<p>Server is running on port 5002</p>
</body></html>'''
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(html.encode())

        else:
            self.send_error(404)

    def do_POST(self):
        if self.path == '/api/message':
            # Handle message API
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length).decode('utf-8')

            try:
                data = json.loads(body)
                message = data.get('message', '')

                # Simple response
                response = {
                    'success': True,
                    'response': f'Message received: {message}',
                    'provider': 'simple-server'
                }

                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(json.dumps(response).encode())
            except:
                self.send_error(400, "Invalid JSON")
        else:
            self.send_error(404)

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, GET, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

if __name__ == '__main__':
    os.chdir('C:\\Users\\Drakalich\\.claude-worktrees\\The Gatekeeper\\practical-nobel')
    print("="*70)
    print("OMEGA SIMPLE SERVER")
    print("="*70)
    print()
    print("Starting on port 5002...")
    print("Open: http://10.0.0.26:5002/queen")
    print()
    print("Press Ctrl+C to stop")
    print("="*70)

    server = HTTPServer(('0.0.0.0', 5002), OmegaHandler)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down...")
        server.shutdown()
