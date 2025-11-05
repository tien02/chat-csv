import uvicorn
from config.app import settings
from fastapi import FastAPI
from schema.main import Query, Response
from src import CSVChatbot

app = FastAPI(title=settings.APP_NAME)

chatbot = CSVChatbot(csv_file="data/shipments.csv")


@app.get("/")
async def root():
    return {"message": f"{settings.APP_NAME}", "debug": settings.DEBUG}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/chat", response_model=Response)
async def chat(request: Query):
    query = request.query
    response = chatbot.chat(query=query)
    return Response(response=response)


if __name__ == "__main__":
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=settings.CHAT_APP_PORT,
    )
