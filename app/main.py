from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {
        "message": "FastAPI CI/CD Demo"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.get("/users")
def users():
    return {
        "users": [
            {
                "id": 1,
                "name": "John"
            },
            {
                "id": 2,
                "name": "Alice"
            }
        ]
    }