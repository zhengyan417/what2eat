# src/main.py
from fastapi import FastAPI, Depends

from src.core.config import get_settings, Settings

app = FastAPI(description="FastAPI 练习项目实战")

# 路由引入
@app.get("/")
def read_root(
    settings: Settings = Depends(get_settings),
):
    return {
        "message": f"Hello from {settings.app_name}",
        "database_url": settings.database_url,
        "jwt_secret": settings.jwt_secret,
    }

@app.get("/health")
async def health_check():
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("src.main:app", host="127.0.0.1", port=8000, reload=True)