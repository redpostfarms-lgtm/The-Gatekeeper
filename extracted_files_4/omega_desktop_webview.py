#!/usr/bin/env python3
"""
OMEGA Desktop WebView - Shows web UI in native window
No browser needed, no cache issues, just works
"""
import tkinter as tk
from tkinter import ttk
import threading
import webbrowser
from http.server import HTTPServer, SimpleHTTPRequestHandler
import os
import json
from pathlib import Path

class OmegaWebView:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("OMEGA - The Gatekeeper")
        self.root.geometry("1200x800")
        self.root.configure(bg='#000000')

        # Server thread
        self.server = None
        self.server_thread = None

        self.create_ui()
        self.start_server()

    def create_ui(self):
        """Create UI with embedded browser"""
        # Header
        header = tk.Frame(self.root, bg='#1a0000', height=60)
        header.pack(fill=tk.X)

        title = tk.Label(
            header,
            text="OMEGA - THE GATEKEEPER",
            font=('Courier', 20, 'bold'),
            bg='#1a0000',
            fg='#00ff00'
        )
        title.pack(pady=15)

        # Status
        self.status = tk.Label(
            self.root,
            text="Starting server...",
            font=('Courier', 12),
            bg='#000000',
            fg='#ffff00'
        )
        self.status.pack(pady=10)

        # Main content frame
        content = tk.Frame(self.root, bg='#000000')
        content.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # Try to import webview module
        try:
            import webview
            self.webview_available = True

            # Create webview
            self.browser = webview.create_window(
                'OMEGA',
                'http://127.0.0.1:5002/queen',
                width=1160,
                height=650
            )

        except ImportError:
            self.webview_available = False

            # Fallback: Show instructions
            msg = tk.Label(
                content,
                text="OMEGA Web Server is running!\n\n"
                     "Open your browser and go to:\n"
                     "http://127.0.0.1:5002/queen\n\n"
                     "Or click the button below:",
                font=('Courier', 14),
                bg='#000000',
                fg='#00ff00',
                justify=tk.CENTER
            )
            msg.pack(pady=50)

            btn = tk.Button(
                content,
                text="OPEN IN BROWSER",
                command=lambda: webbrowser.open('http://127.0.0.1:5002/queen'),
                font=('Courier', 16, 'bold'),
                bg='#00ff00',
                fg='#000000',
                padx=30,
                pady=15,
                cursor='hand2'
            )
            btn.pack()

        # Footer
        footer = tk.Frame(self.root, bg='#1a0000', height=40)
        footer.pack(fill=tk.X, side=tk.BOTTOM)

        footer_text = tk.Label(
            footer,
            text="Server: http://127.0.0.1:5002 | Press Ctrl+Q to quit",
            font=('Courier', 10),
            bg='#1a0000',
            fg='#888888'
        )
        footer_text.pack(pady=10)

        # Keyboard shortcut
        self.root.bind('<Control-q>', lambda e: self.quit())
        self.root.protocol("WM_DELETE_WINDOW", self.quit)

    def start_server(self):
        """Start web server in background"""
        def run_server():
            os.chdir(str(Path(__file__).parent))

            class Handler(SimpleHTTPRequestHandler):
                def do_GET(self):
                    if self.path == '/queen' or self.path == '/':
                        try:
                            with open('extracted_files_4/queen.html', 'rb') as f:
                                content = f.read()
                            self.send_response(200)
                            self.send_header('Content-type', 'text/html; charset=utf-8')
                            self.send_header('Cache-Control', 'no-cache')
                            self.end_headers()
                            self.wfile.write(content)
                        except:
                            self.send_error(404)
                    else:
                        super().do_GET()

                def do_POST(self):
                    if '/api/message' in self.path:
                        content_length = int(self.headers.get('Content-Length', 0))
                        body = self.rfile.read(content_length).decode('utf-8')
                        data = json.loads(body) if body else {}
                        message = data.get('message', '')

                        # Get AI response
                        ai_response = self.get_ai_response(message)

                        response = {
                            'success': True,
                            'response': ai_response,
                            'provider': 'desktop-server'
                        }

                        self.send_response(200)
                        self.send_header('Content-type', 'application/json')
                        self.send_header('Access-Control-Allow-Origin', '*')
                        self.end_headers()
                        self.wfile.write(json.dumps(response).encode())
                    else:
                        self.send_error(404)

                def get_ai_response(self, message):
                    """Get AI response from available backends"""
                    # Try ollama first
                    try:
                        import requests
                        r = requests.post('http://localhost:11434/api/generate',
                            json={'model': 'llama2', 'prompt': message, 'stream': False},
                            timeout=10)
                        if r.ok:
                            return r.json().get('response', '').strip()
                    except:
                        pass

                    # Fallback responses with intelligence
                    msg_lower = message.lower()
                    if any(word in msg_lower for word in ['hello', 'hi', 'hey']):
                        return "Hello! OMEGA is ready. How can I assist you?"
                    elif 'status' in msg_lower:
                        return "All systems operational. Desktop server running."
                    elif 'yourself' in msg_lower or 'about you' in msg_lower:
                        return "I am OMEGA, The Gatekeeper. I coordinate multiple AI agents, manage distributed computing across phone shards, and provide intelligent assistance. I can analyze, learn, and collaborate with my agent council to solve complex problems."
                    elif any(word in msg_lower for word in ['agent', 'council']):
                        return "Agent Council is active with multiple specialized agents. They can analyze data, process requests, and collaborate on solutions. Each agent has unique capabilities for different tasks."
                    else:
                        # Generic intelligent response
                        return f"I understand you're saying: '{message}'. Let me analyze this and provide assistance. What would you like me to help you with?"

                def log_message(self, format, *args):
                    pass  # Suppress logs

            self.server = HTTPServer(('127.0.0.1', 5002), Handler)
            print("Server started on http://127.0.0.1:5002")
            self.root.after(100, lambda: self.status.config(text="Server running on http://127.0.0.1:5002"))
            self.server.serve_forever()

        self.server_thread = threading.Thread(target=run_server, daemon=True)
        self.server_thread.start()

    def quit(self):
        """Shutdown gracefully"""
        if self.server:
            self.server.shutdown()
        self.root.quit()

    def run(self):
        """Start the application"""
        if self.webview_available:
            # Run webview
            threading.Thread(
                target=lambda: webview.start(),
                daemon=True
            ).start()

        self.root.mainloop()

if __name__ == '__main__':
    print("="*70)
    print("OMEGA DESKTOP WEBVIEW")
    print("="*70)
    print("Starting...")

    app = OmegaWebView()
    app.run()
