import http.server
import os
import socket
import socketserver
import threading
import webbrowser


def find_open_port(start: int = 8000, end: int = 8010) -> int:
    for port in range(start, end + 1):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(0.5)
            try:
                sock.bind(("127.0.0.1", port))
                return port
            except OSError:
                continue
    raise RuntimeError("No open port found in range 8000-8010")


def serve_directory(directory: str, port: int) -> socketserver.TCPServer:
    os.chdir(directory)
    handler = http.server.SimpleHTTPRequestHandler
    httpd = socketserver.TCPServer(("", port), handler)
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    return httpd


def main():
    project_dir = os.path.abspath(os.path.dirname(__file__))
    port = find_open_port()
    httpd = serve_directory(project_dir, port)
    try:
        url = f"http://localhost:{port}/index.html"
        print(f"Serving '{project_dir}' at {url}")
        print("Press Ctrl+C to stop.")
        webbrowser.open(url)
        # Keep the main thread alive while the server runs in the background
        threading.Event().wait()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.shutdown()
        httpd.server_close()


if __name__ == "__main__":
    main()


