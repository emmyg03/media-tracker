from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

import requests
import sqlite3


app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")


templates = Jinja2Templates(directory="templates")

def enrich_media(data):

    api_url = "https://api.imdbapi.dev/titles/"  # Replace with your API endpoint
    

    for m in data["media"]:
        service_endpoint = api_url + m["titleId"]
        response = requests.get(service_endpoint)

        # Check for successful response (status code 200)
        if response.status_code == 200:
            rsp = response.json()  # Parse JSON response into a Python dictionary
            m["title"] = rsp["primaryTitle"]
            m["url"] = rsp["primaryImage"]["url"]
            m["tags"] = rsp["genres"]
            m["mediaType"] = rsp["type"]
        else:
            print(f"Error: {response.status_code} - {response.text}")

    return data


def fetch_media_for_user (userId: int):
    # Connect to the SQLite database. If the database file doesn't exist, it will be created.
    conn = sqlite3.connect('media.db')

    # Create a cursor object, which allows you to execute SQL commands.
    cursor = conn.cursor()

    # Execute a SELECT query to retrieve data.
    cursor.execute("SELECT u.id, u.email, u.username, um.rating, m.titleId FROM users u JOIN users_media um ON u.id = um.user_id JOIN media m ON m.id = um.media_id WHERE u.id = ?", (userId,))

    # Fetch all the results from the query.
    rows = cursor.fetchall()

    data = {}
    data_media = []
    for row in rows:
        if id not in data:
            data["id"] = row[0]
            data["email"] = row[1]
            data["username"] = row[2]
        media = {}
        media["rating"] = row[3]
        media["titleId"] = row[4]
        data_media.append(media)

    data["media"] = data_media

    # Close the database connection.
    conn.close()

    return enrich_media(data)

@app.get("/home/{id}", response_class=HTMLResponse)
async def read_item(request: Request, id: str):
    data = fetch_media_for_user(id)
    return templates.TemplateResponse(
        request=request, name="home.html", context=data
    )
