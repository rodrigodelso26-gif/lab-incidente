from flask import Flask, request
import logging, os

app = Flask(__name__)
os.makedirs("logs", exist_ok=True)

# --- WEB ACCESS LOG ---
web_logger = logging.getLogger("web")
web_logger.setLevel(logging.INFO)
wh = logging.FileHandler("logs/web_access.log")
wh.setFormatter(logging.Formatter("%(asctime)s %(message)s"))
web_logger.addHandler(wh)

# --- APP LOG ---
app_logger = logging.getLogger("app")
app_logger.setLevel(logging.INFO)
ah = logging.FileHandler("logs/app.log")
ah.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
app_logger.addHandler(ah)

@app.after_request
def after(resp):
    web_logger.info(f'{request.remote_addr} "{request.method} {request.path}" {resp.status_code}')
    return resp

@app.route("/")
def home():
    app_logger.info("Home accessed (200)")
    return "OK 200"

@app.route("/error")
def error():
    app_logger.error("Simulated server error (500)")
    1/0

@app.errorhandler(404)
def nf(e):
    app_logger.warning(f"Not found (404): {request.path}")
    return "404", 404

@app.errorhandler(500)
def err(e):
    app_logger.error("Internal error handler triggered (500)")
    return "ERROR 500", 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)