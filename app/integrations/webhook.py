from http.server import BaseHTTPRequestHandler
import json
import app.utils.logger


alert = False
alert_type = None
payload = None

# All of this authored by Claude
class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        global alert, alert_type, payload
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length) if length else b""
        payload = body.decode(errors="replace")
        try:
            data = json.loads(body)
            if data.get("alarm", {}).get("type") == "PEOPLE" or data.get("alarm", {}).get("type") == "ANIMAL":
                alert = True
                alert_type = data.get("alarm", {}).get("type")
                payload = data
        except json.JSONDecodeError:
            print("Non-JSON payload received:", body.decode(errors="replace"))
        self.send_response(200)
        self.end_headers()

def camera_alert():
    global alert, alert_type
    if alert:
        app.utils.logger.iprint(f"Webhook received, motion detected: {alert_type}")
        alert = False
        return True
    return False
