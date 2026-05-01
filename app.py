from fastapi import FastAPI
from routes.marketing import router as marketing_router
from config import config

app = FastAPI(
    title="Smart Marketing Content Platform",
    description="智能营销文案创作平台 - 基于多Agent协作的AI驱动营销内容生成系统",
    version="1.0.0"
)

app.include_router(marketing_router)

@app.get("/")
async def root():
    return {
        "message": "Smart Marketing Content Platform",
        "description": "AI驱动的智能营销文案创作平台",
        "endpoints": {
            "/marketing/generate": "生成营销文案",
            "/marketing/platforms": "获取支持的平台列表",
            "/marketing/styles": "获取支持的内容风格"
        }
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "model": config.OPENAI_MODEL}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)