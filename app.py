from flask import Flask, request, redirect, url_for
import json, os

app = Flask(__name__)
TASKS_FILE = "tasks.json"

def load_tasks():
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE) as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f)

@app.route("/")
def index():
    tasks = load_tasks()
    items = ""
    for t in tasks:
        done = "line-through" if t["done"] else "none"
        check = "✓" if t["done"] else "○"
        items += f'''<li style="margin:8px 0;display:flex;gap:10px;align-items:center">
            <a href="/toggle/{t["id"]}" style="text-decoration:none;font-size:1.2rem">{check}</a>
            <span style="flex:1;text-decoration:{done}">{t["text"]}</span>
            <a href="/delete/{t["id"]}" style="color:red;text-decoration:none">✕</a>
        </li>'''
    if not items:
        items = "<li style='color:gray'>No tasks yet. Add one above!</li>"
    return f'''<!DOCTYPE html>
<html><head><title>Todo App</title></head>
<body style="font-family:sans-serif;max-width:500px;margin:40px auto;padding:0 20px">
<h1>📝 Todo App</h1>
<form action="/add" method="POST" style="display:flex;gap:10px;margin-bottom:20px">
  <input name="task" placeholder="Add a task..." required
    style="flex:1;padding:10px;border:1px solid #ccc;border-radius:6px">
  <button type="submit"
    style="padding:10px 16px;background:#667eea;color:white;border:none;border-radius:6px;cursor:pointer">
    Add
  </button>
</form>
<ul style="list-style:none;padding:0">{items}</ul>
</body></html>'''

@app.route("/add", methods=["POST"])
def add():
    text = request.form.get("task", "").strip()
    if text:
        tasks = load_tasks()
        tasks.append({{"id": len(tasks)+1, "text": text, "done": False}})
        save_tasks(tasks)
    return redirect(url_for("index"))

@app.route("/delete/<int:tid>")
def delete(tid):
    tasks = [t for t in load_tasks() if t["id"] != tid]
    save_tasks(tasks)
    return redirect(url_for("index"))

@app.route("/toggle/<int:tid>")
def toggle(tid):
    tasks = load_tasks()
    for t in tasks:
        if t["id"] == tid:
            t["done"] = not t["done"]
    save_tasks(tasks)
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)