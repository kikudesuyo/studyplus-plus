from dotenv import load_dotenv
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from api.external.discord.notifiler import DiscordNotifier
from api.routes import r
from api.utils.error_reporter import ErrorReporter

load_dotenv()

app = FastAPI()


# Exception handler to report errors
@app.exception_handler(Exception)
async def exception_handler(request: Request, exc: Exception):
    dicrod_notifier = DiscordNotifier()
    ErrorReporter(dicrod_notifier).report_exception(request, exc)
    return JSONResponse(status_code=500, content={"detail": "Internal Server Error"})


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(r)
