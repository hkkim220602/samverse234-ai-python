from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(
    title="SAMVERSECORE",
    description="AI & Technology Platform",
    version="1.0.0"
)


@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
    <html lang="ko">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport"
              content="width=device-width, initial-scale=1.0">
        <title>SAMVERSECORE</title>
        <style>
            body {
                margin: 0;
                background: #101010;
                color: #ffffff;
                font-family: Arial, sans-serif;
                display: flex;
                justify-content: center;
                align-items: center;
                min-height: 100vh;
                text-align: center;
            }

            h1 {
                font-size: 48px;
                letter-spacing: 4px;
            }

            p {
                color: #aaaaaa;
            }
        </style>
    </head>
    <body>
        <main>
            <div>
                <h1>SAMVERSECORE</h1>
            </div>
            <div>
                <p>AI & Technology Platform</p>
            </div>
            <div>
                <p>Coming Soon</p>
            </div>
        </main>
    </body>
    </html>
    """


@app.get("/api/health")
def health():
    return {
        "service": "SAMVERSECORE",
        "status": "online"
    }