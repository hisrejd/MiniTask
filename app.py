from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)

tasks = []
next_id = 1

HTML = """
<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>MiniTask</title>
<style>
* { box-sizing: border-box; }
body {
    margin: 0;
    font-family: Arial, sans-serif;
    background: #171526;
    color: white;
    padding: 50px 20px;
}
.container {
    max-width: 600px;
    margin: auto;
    background: #242139;
    padding: 30px;
    border-radius: 18px;
}
h1 { color: #bca7ff; }
form { display: flex; gap: 10px; }
input {
    flex: 1;
    padding: 13px;
    border: 0;
    border-radius: 8px;
    min-width: 0;
}
button {
    border: 0;
    border-radius: 8px;
    padding: 12px;
    cursor: pointer;
    background: #9474ed;
    color: white;
}
.task {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    background: #34304b;
    padding: 12px;
    border-radius: 9px;
    margin-top: 12px;
}
.done {
    text-decoration: line-through;
    opacity: .5;
}
.actions { display: flex; gap: 6px; }
.delete { background: #d65b75; }
p { color: #c4bfd8; }
</style>
</head>
<body>
<div class="container">
    <h1>✦ MiniTask</h1>
    <p>Твой личный список задач</p>

    <form action="/add" method="POST">
        <input name="task" placeholder="Новая задача..." required>
        <button type="submit">Добавить</button>
    </form>

    <h3>Мои задачи: {{ tasks|length }}</h3>

    {% for task in tasks %}
    <div class="task">
        <span class="{{ 'done' if task.done else '' }}">
            {{ task.text }}
        </span>
        <div class="actions">
            <form action="/toggle/{{ task.id }}" method="POST">
                <button type="submit">✓</button>
            </form>
            <form action="/delete/{{ task.id }}" method="POST">
                <button class="delete" type="submit">×</button>
            </form>
        </div>
    </div>
    {% else %}
    <p>Пока задач нет. Добавь первую!</p>
    {% endfor %}
</div>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML, tasks=tasks)

@app.route("/add", methods=["POST"])
def add():
    global next_id
    text = request.form.get("task", "").strip()
    if text:
        tasks.append({
            "id": next_id,
            "text": text,
            "done": False
        })
        next_id += 1
    return redirect("/")

@app.route("/toggle/<int:task_id>", methods=["POST"])
def toggle(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = not task["done"]
    return redirect("/")

@app.route("/delete/<int:task_id>", methods=["POST"])
def delete(task_id):
    global tasks
    tasks = [t for t in tasks if t["id"] != task_id]
    return redirect("/")

if __name__ == "__main__":
    import threading
    import webbrowser

    url = "http://127.0.0.1:5000"
    threading.Timer(1.5, lambda: webbrowser.open(url)).start()

    app.run(host="127.0.0.1", port=5000, debug=False)