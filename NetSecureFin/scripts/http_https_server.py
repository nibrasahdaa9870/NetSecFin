import http.server
import ssl
import json
import sys

class NetSecureFinHandler(http.server.BaseHTTPRequestHandler):
    def do_POST(self):
        content_length = int(self.headers.get('Content-Length', 0))
        post_data = self.rfile.read(content_length).decode('utf-8')
        
        print(f"\n[RECEIVED REQUEST] Path: {self.path}")
        print(f"[PAYLOAD] {post_data}")

        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        response = {
            "status": "approved",
            "message": "Synthetic BNPL application processed",
            "protocol": "HTTPS/TLS" if isinstance(self.connection, ssl.SSLSocket) else "PLAIN_HTTP"
        }
        self.wfile.write(json.dumps(response).encode('utf-8'))

    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-Type', 'text/html')
        self.end_headers()
        html = """
        <html><body>
        <h2>NetSecureFin Local Test Server</h2>
        <p>Status: Active | Send POST request to /api/bnpl-apply</p>
        </body></html>
        """
        self.wfile.write(html.encode('utf-8'))

def run_server(mode="http"):
    host = "127.0.0.1"
    if mode == "https":
        port = 8443
        server = http.server.HTTPServer((host, port), NetSecureFinHandler)
        context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        context.load_cert_chain(certfile="cert.pem", keyfile="key.pem")
        server.socket = context.wrap_socket(server.socket, server_side=True)
        print(f"[*] Running NetSecureFin HTTPS/TLS Test Server on https://{host}:{port}")
    else:
        port = 8080
        server = http.server.HTTPServer((host, port), NetSecureFinHandler)
        print(f"[*] Running NetSecureFin Plain HTTP Test Server on http://{host}:{port}")
    
    server.serve_forever()

if __name__ == "__main__":
    mode = sys.argv[1].lower() if len(sys.argv) > 1 else "http"
    run_server(mode)