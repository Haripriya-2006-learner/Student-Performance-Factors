import argparse
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
import os
import pandas as pd

HOST = "127.0.0.1"
DEFAULT_PORT = 8501
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load cleaned dataset and project outputs read-only (never modifies CSVs)
df = pd.read_csv(os.path.join(BASE_DIR, "StudentPerformanceFactors_processed.csv"))
DATASET_RECORDS = df.to_dict(orient="records")
COLUMNS = df.columns.tolist()


def read_text_safe(filename):
    path = os.path.join(BASE_DIR, filename)
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    return ""


class DashboardHandler(SimpleHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE_DIR, **kwargs)

    def do_GET(self):
        path = self.path.split("?")[0]
        if path in ("/", "/index.html", "/dashboard"):
            self.path = "/dashboard.html"
            return super().do_GET()

        if path == "/api/summary":
            payload = {
                "shape": list(df.shape),
                "columns": COLUMNS,
                "missing": int(df.isnull().sum().sum()),
                "duplicates": int(df.duplicated().sum()),
                "eda_results": read_text_safe("eda_results.txt"),
                "manipulation_results": read_text_safe("data_manipulation_results.txt"),
                "statistical_results": read_text_safe("statistical_analysis_results.txt"),
                "insights_md": read_text_safe("analysis_insights.md"),
                "report_md": read_text_safe("Student_Performance_Data_Analysis_Report.md"),
                "records": DATASET_RECORDS,
            }
            body = json.dumps(payload).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        return super().do_GET()

    def log_message(self, format, *args):
        pass


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Student Performance Analytics Localhost Dashboard")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT, help="Port to listen on (default: 8501)")
    args = parser.parse_args()

    server = ThreadingHTTPServer((HOST, args.port), DashboardHandler)
    print(f"Student Performance Analytics Dashboard running at http://localhost:{args.port}", flush=True)
    server.serve_forever()
