from fastapi import FastAPI

app = FastAPI(
    title="Mathe-Macher API",
    description="Backend für die Mathe-Macher Lernplattform",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Mathe-Macher API läuft!",
        "status": "online"
    }
