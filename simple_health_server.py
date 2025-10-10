#!/usr/bin/env python3
"""
Simple health check server for Railway
Starts immediately and stays running
"""

import os
import sys
import time
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
import json

class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/health' or self.path == '/':
            # Simple health check response
            response = {
                "status": "healthy",
                "service": "da-vault-bot",
                "timestamp": int(time.time()),
                "uptime": int(time.time() - start_time)
            }
            
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(response).encode())
        else:
            self.send_response(404)
            self.end_headers()
    
    def log_message(self, format, *args):
        # Suppress default logging
        pass

def start_health_server():
    """Start the health check server"""
    global start_time
    start_time = time.time()
    
    port = int(os.getenv('PORT', 8000))
    server = HTTPServer(('0.0.0.0', port), HealthHandler)
    
    print(f"🏥 Health check server started on port {port}")
    print(f"   Health endpoint: http://0.0.0.0:{port}/health")
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("🛑 Health server stopped")
        server.shutdown()

if __name__ == "__main__":
    start_health_server()
