import http.server
import socketserver
import os

PORT = 8080

class Handler(http.server.SimpleHTTPRequestHandler):
    pass

# Ekranni tozalash
os.system('cls' if os.name == 'nt' else 'clear')

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"🚀 Mahalliy Web-Server ishga tushdi!")
    print(f"🌐 Brauzeringizni ochib quyidagi manzilga kiring:")
    print(f"👉 http://localhost:{PORT}")
    print("\nServerni to'xtatish uchun CTRL+C bosing.")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n🛑 Server to'xtatildi.")