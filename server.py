from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import time, random

app = FastAPI()

game = {"start": None, "crash": None, "active": False}

@app.get("/", response_class=HTMLResponse)
def index():
    return open("index.html", encoding="utf-8").read()

@app.post("/start")
def start_game():
    game["start"] = time.time()
    game["crash"] = round(random.uniform(1.5, 6), 2)
    game["active"] = True
    return {"ok": True}

@app.get("/state")
def state():
    if not game["active"]:
        return {"active": False}
    m = round(1 + (time.time() - game["start"]) * 0.5, 2)
    if m >= game["crash"]:
        game["active"] = False
        return {"active": False, "crashed": True, "point": game["crash"]}
    return {"active": True, "multiplier": m}
