from flask import Flask, redirect, render_template_string
from redis import Redis
import os

app = Flask(__name__)
db = Redis(host=os.getenv("REDIS_HOST", "redis"), port=6379,
           decode_responses=True)

HTML = """
<!DOCTYPE html>
<html lang="en">
<head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Cloud Coffee Shop</title>
<style>
body {font-family: Arial,sans-serif;background:#f5eee6;text-align:center;padding:40px 15px;}
.card {background:white;max-width:500px;margin:auto;padding:30px;border-radius:12px;}
button {background:#795548;color:white;padding:12px 25px;border:0;border-radius:6px;cursor:pointer;}
</style></head>
<body><div class="card">
<h1>Cloud Coffee Shop</h1><p>Powered by AWS EC2, Docker and Redis</p><hr>
<h2>Espresso - 650 Ft</h2><p>Orders: {{ espresso }}</p>
<form method="post" action="/order/espresso"><button>Order Espresso</button></form>
<h2>Cappuccino - 950 Ft</h2><p>Orders: {{ cappuccino }}</p>
<form method="post" action="/order/cappuccino"><button>Order Cappuccino</button></form>
<hr><h2>Total revenue: {{ revenue }} Ft</h2>
</div></body></html>
"""

@app.get("/")
def index():
    espresso = int(db.get("espresso") or 0)
    cappuccino = int(db.get("cappuccino") or 0)
    return render_template_string(HTML, espresso=espresso, cappuccino=cappuccino,
                                  revenue=espresso * 650 + cappuccino * 950)

@app.get("/health")
def health():
    try:
        db.ping()
    except Exception:
        return {"status": "unavailable"}, 503
    return {"status": "ok"}

@app.post("/order/<product>")
def order(product):
    if product in ("espresso", "cappuccino"):
        db.incr(product)
    return redirect("/")
