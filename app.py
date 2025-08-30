import logging
from flask import Flask, request, redirect

app = Flask(__name__)

logger = logging.getLogger("request_logger")
logger.setLevel(logging.INFO)

fh = logging.FileHandler("requests.log")
ch = logging.StreamHandler()

formatter = logging.Formatter(
    "%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
fh.setFormatter(formatter)
ch.setFormatter(formatter)

logger.addHandler(fh)
logger.addHandler(ch)

@app.before_request
def log_request_info():
    if request.path.startswith("/fetch"):
        log_lines = []
        log_lines.append("\n")
        log_lines.append("===== Incoming Request =====")
        log_lines.append(f"Path     : {request.path}")
        log_lines.append(f"Method   : {request.method}")
        log_lines.append("Headers  :")
        for header, value in request.headers.items():
            log_lines.append(f"  > {header}: {value}")
        if request.args:
            query_str = request.query_string.decode(errors="ignore")
            log_lines.append(f"Query    : ?{query_str}" if query_str else "")
        body_bytes = request.get_data()
        if body_bytes:
            try:
                log_lines.append(f"Body     : {body_bytes.decode(errors='ignore')}")
            except Exception as e:
                log_lines.append(f"Body     : <decode error: {e}>")

        log_lines.append("============================\n")
        logger.info("\n".join(log_lines))

@app.route("/aws308")
def to_metadata():
    # Redirect permanen ke AWS Metadata Service (IMDSv1)
    return redirect("http://169.254.169.254/latest/meta-data/", code=308)

@app.route("/")
def index():
    return "OOB Catcher"

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5555, debug=True)
