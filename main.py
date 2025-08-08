from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates  # 타임리프같은 것

app = FastAPI()

# 정적 파일 제공
# http://localhost:8080/static
app.mount("/static", StaticFiles(directory="static"), name="static")

# HTML 템플릿 제공
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)  # 진자 쓰겠다. 아래에는 비동기함수
async def get_page(request: Request):
    return templates.TemplateResponse("index.html", {"request":request})

@app.get("/api/data")
async def get_data():
    return {"message":"FastAPI에서 보내는 데이터입니다"}