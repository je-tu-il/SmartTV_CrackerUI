"""
SmartTV CrackerUI - Backend Server
Port: 8096
"""
import os, sys, json, http.server, socketserver, urllib.parse, urllib.request

PORT = 8096
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


CHANNELS = [
    {"id": "c1", "name": "France 24 HD", "group": "Actualités", "url": "https://iptv-org.github.io/iptv/index.m3u", "logo": "🌐"},
    {"id": "c2", "name": "Euronews Français", "group": "Information", "url": "https://iptv-org.github.io/iptv/index.m3u", "logo": "🌍"},
    {"id": "c3", "name": "Jellyfin Media", "group": "Médiathèque Locale", "url": "http://localhost:8096", "logo": "🍿"},
    {"id": "c4", "name": "Retro Gaming Hub", "group": "Émulateurs", "url": "#retro", "logo": "🎮"}
]

EXPLOIT_GUIDES = [
    {"os": "Android TV", "method": "ADB over Wi-Fi (Port 5555)", "status": "Root / Sideload OK"},
    {"os": "LG webOS", "method": "RootMyTV (Faille buffer Homebrew Channel)", "status": "Compatible WebOS 3.5-7.0"},
    {"os": "Samsung Tizen", "method": "Mode Développeur + SDB Certificate", "status": "Sideload WGT OK"}
]

def handle_get(handler, parsed):
    if parsed.path == "/api/tv_hub":
        handler.send_response(200)
        handler.send_header("Content-Type", "application/json")
        handler.end_headers()
        handler.wfile.write(json.dumps({"channels": CHANNELS, "exploit_guides": EXPLOIT_GUIDES}).encode("utf-8"))
        return True
    return False

def handle_post(handler, parsed, payload):
    return False


class CustomHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == "/health":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"status": "healthy", "service": "SmartTV_CrackerUI", "port": PORT}).encode("utf-8"))
            return
        if handle_get(self, parsed):
            return
        return super().do_GET()

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        content_len = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(content_len).decode("utf-8") if content_len > 0 else "{}"
        try:
            payload = json.loads(body)
        except Exception:
            payload = {}
        if handle_post(self, parsed, payload):
            return
        self.send_response(404)
        self.end_headers()

if __name__ == "__main__":
    socketserver.TCPServer.allow_reuse_address = True
    os.chdir(BASE_DIR)
    with socketserver.TCPServer(("", PORT), CustomHandler) as httpd:
        print(f"[SmartTV CrackerUI] Serveur actif sur http://localhost:{PORT}")
        httpd.serve_forever()
