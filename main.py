from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

import requests

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")


templates = Jinja2Templates(directory="templates")

def fetch_media_for_user(user_id: int):

    # https://api.imdbapi.dev/titles/
    data = {
        "id": user_id,
        "email": "emma.gaeke@gmail.com",
        "username": "emmy",
        "media": [
            {
                "id": 1,
                "titleId": "tt0173886",
                #"type": "movie",
                #"title": "Halloweentown",
                "rating": 3,
                #"tags": ["horror"],
                #"image": "https://m.media-amazon.com/images/I/71FQqhhfwxL._AC_UY327_FMwebp_QL65_.jpg"
            },
            {
                "id": 2,
                "titleId": "tt0073195",
                #"type": "movie",
                #"title": "Jaws",
                "rating": 4,
                #"tags": ["horror", "classic"],
                #"image": "https://m.media-amazon.com/images/I/710Lr9yiigL._AC_UY327_FMwebp_QL65_.jpg"
            },
            {
                "id": 3,
                "titleId": "tt5040012",
                #"type": "movie",
                #"title": "Nosferatu",
                "rating": 5,
                #"tags": ["horror", "thriller"],
                #"image": "https://m.media-amazon.com/images/I/813KZa-5clL._AC_UY327_FMwebp_QL65_.jpg"
            },
            {
                "id": 4,
                "titleId": "tt2243973",
                #"type": "movie",
                #"title": "Hannibal",
                "rating": 5,
                #"tags": ["horror", "thriller"],
            },
            {
                "id": 5,
                "titleId": "tt3718778",
                "rating": 5,
            }
        ]
    }


    api_url = "https://api.imdbapi.dev/titles/"  # Replace with your API endpoint
    

    for m in data["media"]:
        service_endpoint = api_url + m["titleId"]
        response = requests.get(service_endpoint)

        # Check for successful response (status code 200)
        if response.status_code == 200:
            rsp = response.json()  # Parse JSON response into a Python dictionary
            print("Data received:", rsp)
            m["title"] = rsp["primaryTitle"]
            m["url"] = rsp["primaryImage"]["url"]
            m["tags"] = rsp["genres"]
            m["mediaType"] = rsp["type"]
        else:
            print(f"Error: {response.status_code} - {response.text}")

    return data

@app.get("/home/{id}", response_class=HTMLResponse)
async def read_item(request: Request, id: str):
    data = fetch_media_for_user(id)
    return templates.TemplateResponse(
        request=request, name="home.html", context=data
    )
