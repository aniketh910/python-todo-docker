from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

tasks = []

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title> Todo App</title>

    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;500;700&display=swap" rel="stylesheet">

    <style>
        body {
            font-family: 'Poppins', sans-serif;
            background: linear-gradient(135deg, #1f1c2c, #928dab);
            margin: 0;
            height: 100vh;
        }

        .container {
            max-width: 500px;
            margin: 60px auto;
            padding: 25px;
            border-radius: 15px;
            background: rgba(255,255,255,0.1);
            backdrop-filter: blur(12px);
            box-shadow: 0 8px 30px rgba(0,0,0,0.3);
            color: white;
            animation: fadeIn 0.8s ease;
        }

        @keyframes fadeIn {
            from {opacity:0; transform: translateY(20px);}
            to {opacity:1; transform: translateY(0);}
        }

        h2 {
            text-align: center;
        }

        form {
            display: flex;
            margin: 20px 0;
        }

        input {
            flex: 1;
            padding: 10px;
            border-radius: 10px;
            border: none;
            outline: none;
        }

        button {
            margin-left: 10px;
            border: none;
            border-radius: 10px;
            padding: 10px 15px;
            background: #00c6ff;
            color: white;
            cursor: pointer;
            transition: 0.3s;
        }

        button:hover {
            background: #0072ff;
            transform: scale(1.05);
        }

        ul {
            list-style: none;
            padding: 0;
        }

        li {
            display: flex;
            justify-content: space-between;
            align-items: center;
            background: rgba(255,255,255,0.15);
            margin-bottom: 10px;
            padding: 10px;
            border-radius: 10px;
            transition: 0.3s;
            animation: slideIn 0.3s ease;
        }

        @keyframes slideIn {
            from {opacity:0; transform: translateX(-10px);}
            to {opacity:1; transform: translateX(0);}
        }

        li:hover {
            transform: scale(1.02);
            background: rgba(255,255,255,0.25);
        }

        .completed {
            text-decoration: line-through;
            opacity: 0.6;
        }

        .delete {
            background: #ff4b5c;
            border: none;
            padding: 5px 10px;
            border-radius: 8px;
            color: white;
            cursor: pointer;
        }

        .delete:hover {
            background: #ff1e3c;
        }

        .progress {
            height: 8px;
            background: rgba(255,255,255,0.2);
            border-radius: 10px;
            margin-bottom: 15px;
        }

        .progress-bar {
            height: 100%;
            background: #00ffcc;
            border-radius: 10px;
            transition: width 0.5s ease;
        }

        .empty {
            text-align: center;
            opacity: 0.7;
            margin-top: 20px;
        }
    </style>
</head>
<body>

<div class="container">
    <h2>🚀 Todo App</h2>

    <div class="progress">
        <div class="progress-bar" style="width: {{progress}}%"></div>
    </div>

    <form method="POST" action="/add">
        <input type="text" name="task" placeholder="Add a new task..." required>
        <button>Add</button>
    </form>

    {% if tasks %}
    <ul>
        {% for task in tasks %}
        <li>
            <div>
                <a href="/toggle/{{loop.index0}}" style="text-decoration:none; color:white;">
                    {% if task.done %}✅{% else %}⬜{% endif %}
                </a>
                <span class="{{ 'completed' if task.done else '' }}">
                    {{task.text}}
                </span>
            </div>

            <a href="/delete/{{loop.index0}}" class="delete">✖</a>
        </li>
        {% endfor %}
    </ul>
    {% else %}
        <div class="empty">✨ No tasks yet. Add something!</div>
    {% endif %}
</div>

</body>
</html>
"""

@app.route("/")
def index():
    completed = sum(1 for t in tasks if t["done"])
    total = len(tasks)
    progress = int((completed / total) * 100) if total > 0 else 0
    return render_template_string(HTML, tasks=tasks, progress=progress)

@app.route("/add", methods=["POST"])
def add():
    tasks.append({"text": request.form["task"], "done": False})
    return redirect(url_for("index"))

@app.route("/delete/<int:index>")
def delete(index):
    tasks.pop(index)
    return redirect(url_for("index"))

@app.route("/toggle/<int:index>")
def toggle(index):
    tasks[index]["done"] = not tasks[index]["done"]
    return redirect(url_for("index"))

if __name__ == "__main__":
    import os
port = int(os.environ.get("PORT", 5000))
app.run(host="0.0.0.0", port=port)