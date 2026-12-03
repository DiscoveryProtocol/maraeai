
import json
import sqlite3

from contextlib import closing
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlparse

# Import functions from the existing MaraeAI engine
from marae_engine import (
    init_database,
    load_sample_data,
    query_knowledge_base
)


# ==================================================
# APPLICATION SETTINGS
# ==================================================

BASE_DIR = Path(__file__).resolve().parent
WEB_DIR = BASE_DIR / "web"
DATABASE_PATH = BASE_DIR / "marae_knowledge.db"

HOST = "127.0.0.1"
PORT = 8000


# ==================================================
# BROWSER REQUEST HANDLER
# ==================================================

class MaraeAIHandler(SimpleHTTPRequestHandler):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(WEB_DIR), **kwargs)

    # Send JSON responses to the browser
    def send_json(self, data, status=200):

        response = json.dumps(
            data,
            ensure_ascii=False
        ).encode("utf-8")

        self.send_response(status)
        self.send_header(
            "Content-Type",
            "application/json; charset=utf-8"
        )
        self.send_header(
            "Content-Length",
            str(len(response))
        )
        self.end_headers()

        self.wfile.write(response)

    # Handle browser page requests
    def do_GET(self):

        path = urlparse(self.path).path

        if path == "/api/health":
            self.send_json({"status": "ok"})
            return

        super().do_GET()

    # Handle questions sent by the browser
    def do_POST(self):

        path = urlparse(self.path).path

        if path != "/api/chat":
            self.send_json(
                {"error": "Endpoint not found"},
                404
            )
            return

        try:
            content_length = int(
                self.headers.get("Content-Length", 0)
            )

            if content_length <= 0 or content_length > 100_000:
                self.send_json(
                    {"error": "Invalid request size"},
                    400
                )
                return

            request_data = json.loads(
                self.rfile.read(content_length).decode("utf-8")
            )

            user_message = request_data.get("message", "")

            if not isinstance(user_message, str) or not user_message.strip():
                self.send_json(
                    {"error": "Please enter a question"},
                    400
                )
                return

            # Connect to the existing knowledge database
            with closing(
                init_database(str(DATABASE_PATH))
            ) as conn:

                # Process the question using MaraeAI
                result = query_knowledge_base(
                    conn,
                    user_message.strip()
                )

            # Return the result to the browser
            self.send_json(result)

        except (json.JSONDecodeError, UnicodeDecodeError):
            self.send_json(
                {"error": "Invalid request format"},
                400
            )

        except Exception as error:
            print(f"Application error: {error}")

            self.send_json(
                {
                    "error": "Something went wrong processing your question"
                },
                500
            )


# ==================================================
# APPLICATION STARTUP
# ==================================================

def start_application():

    print("=" * 50)
    print("MARAEAI - LOCAL APPLICATION")
    print("=" * 50)

    if not WEB_DIR.exists():
        raise FileNotFoundError(
            "The web directory could not be found."
        )

    # Initialise the existing database and sample data
    with closing(
        init_database(str(DATABASE_PATH))
    ) as conn:

        load_sample_data(conn)

    # Start the local web server
    server = HTTPServer(
        (HOST, PORT),
        MaraeAIHandler
    )

    print()
    print(f"MaraeAI is running at http://{HOST}:{PORT}")
    print("Press CTRL+C to stop the server.")
    print("=" * 50)

    try:
        server.serve_forever()

    except KeyboardInterrupt:
        print("\nStopping MaraeAI...")

    finally:
        server.server_close()


# ==================================================
# START APPLICATION
# ==================================================

if __name__ == "__main__":
    start_application()
