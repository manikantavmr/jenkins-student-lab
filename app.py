import os
from http.server import BaseHTTPRequestHandler, HTTPServer

VERSION = os.environ.get("APP_VERSION", "dev")
WELCOME = "Welcome to the Student Shop"


def final_price(price, discount_percent):
    """Return the price after the discount."""
    return price - (price * discount_percent / 100)


def get_page(path):
    """Return the status code and the text for a page."""
    if path == "/":
        return 200, f"{WELCOME} - version {VERSION}"
    if path == "/health":
        return 200, "OK"
    return 404, "Page not found"


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status, text = get_page(self.path)
        self.send_response(status)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(text.encode())


if __name__ == "__main__":
    print("Student Shop is running on port 5000")
    HTTPServer(("0.0.0.0", 5000), Handler).serve_forever()
