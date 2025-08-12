from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")


templates = Jinja2Templates(directory="templates")

def fetch_media_for_user(user_id: int):
    return {
        "id": user_id,
        "email": "emma.gaeke@gmail.com",
        "username": "emmy",
        "media": [
            {
                "id": 1,
                "type": "movie",
                "title": "Halloweentown",
                "rating": 3
            },
            {
                "id": 2,
                "type": "movie",
                "title": "Jaws",
                "rating": 4
            }
        ]
    }

@app.get("/user/{id}", response_class=HTMLResponse)
async def read_item(request: Request, id: str):
    data = fetch_media_for_user(id)
    return templates.TemplateResponse(
        request=request, name="user.html", context=data
    )
