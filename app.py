from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
tasks = []

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        if 'task' in request.form:
            task = request.form.get('task')
            if task: tasks.append(task)
        elif 'delete_index' in request.form:
            idx = int(request.form.get('delete_index'))
            if 0 <= idx < len(tasks): tasks.pop(idx)
        elif 'clear' in request.form:
            tasks.clear()
        return redirect(url_for('index'))

    task_items = "".join([f'''
        <li>
            <span>{t}</span>
            <form method="POST" style="margin:0;">
                <input type="hidden" name="delete_index" value="{i}">
                <button type="submit" class="del-btn" title="Delete Task">✕</button>
            </form>
        </li>''' for i, t in enumerate(tasks)])

    return f'''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>CloudTask Pro | Student Dashboard</title>
        <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;500;700&display=swap" rel="stylesheet">
        <style>
            * {{ margin: 0; padding: 0; box-sizing: border-box; font-family: 'Inter', sans-serif; }}
            body {{ 
                background: radial-gradient(circle at top right, #1e1e2f, #111119);
                height: 100vh; display: flex; justify-content: center; align-items: center; color: #fff;
                overflow: hidden;
            }}
            .main-container {{
                position: relative; width: 100%; max-width: 420px; padding: 20px;
            }}
            /* Glass Card Effect */
            .glass-card {{ 
                background: rgba(255, 255, 255, 0.03);
                backdrop-filter: blur(20px);
                -webkit-backdrop-filter: blur(20px);
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 24px;
                padding: 40px 30px;
                box-shadow: 0 25px 50px rgba(0,0,0,0.5);
                z-index: 10;
            }}
            h1 {{ 
                font-size: 1.8rem; font-weight: 700; text-align: center; margin-bottom: 30px;
                background: linear-gradient(to right, #00f2fe, #4facfe);
                -webkit-background-clip: text; -webkit-text-fill-color: transparent;
                letter-spacing: -1px;
            }}
            .input-group {{ 
                display: flex; background: rgba(255,255,255,0.05); 
                padding: 5px; border-radius: 16px; margin-bottom: 25px;
                border: 1px solid rgba(255,255,255,0.1);
            }}
            input {{ 
                flex: 1; background: transparent; border: none; padding: 12px 15px; 
                color: white; outline: none; font-size: 0.95rem;
            }}
            .add-btn {{ 
                background: #4facfe; border: none; padding: 0 20px; border-radius: 12px;
                color: white; font-weight: 600; cursor: pointer; transition: 0.3s;
            }}
            .add-btn:hover {{ background: #00f2fe; box-shadow: 0 0 20px rgba(79, 172, 254, 0.4); }}
            
            ul {{ list-style: none; max-height: 280px; overflow-y: auto; padding-right: 5px; }}
            li {{ 
                background: rgba(255, 255, 255, 0.02); margin-bottom: 12px; padding: 16px; 
                border-radius: 16px; display: flex; justify-content: space-between; align-items: center;
                border: 1px solid rgba(255, 255, 255, 0.05); transition: 0.3s;
                animation: fadeIn 0.5s ease;
            }}
            @keyframes fadeIn {{ from {{ opacity: 0; transform: scale(0.95); }} to {{ opacity: 1; transform: scale(1); }} }}
            li:hover {{ background: rgba(255, 255, 255, 0.07); transform: translateY(-2px); border-color: rgba(79, 172, 254, 0.3); }}
            
            .del-btn {{ background: none; border: none; color: #ff4757; font-size: 1.1rem; cursor: pointer; opacity: 0.6; transition: 0.3s; }}
            .del-btn:hover {{ opacity: 1; transform: rotate(90deg); }}
            
            .clear-btn {{ 
                width: 100%; background: transparent; border: 1px solid rgba(255, 71, 87, 0.3); 
                color: #ff4757; padding: 12px; border-radius: 14px; margin-top: 20px; 
                cursor: pointer; font-size: 0.9rem; font-weight: 500; transition: 0.3s;
            }}
            .clear-btn:hover {{ background: rgba(255, 71, 87, 0.1); border-color: #ff4757; }}
            
            /* Decorative background blobs */
            .blob {{
                position: absolute; width: 200px; height: 200px; background: #4facfe;
                filter: blur(80px); border-radius: 50%; z-index: -1; opacity: 0.2;
            }}
            .blob-1 {{ top: -50px; left: -50px; }}
            .blob-2 {{ bottom: -50px; right: -50px; background: #00f2fe; }}
        </style>
    </head>
    <body>
        <div class="main-container">
            <div class="blob blob-1"></div>
            <div class="blob blob-2"></div>
            <div class="glass-card">
                <h1>CloudTask Pro</h1>
                <form method="POST" class="input-group">
                    <input type="text" name="task" placeholder="Write your task here..." required autocomplete="off">
                    <button type="submit" class="add-btn">Add</button>
                </form>
                <ul>{task_items}</ul>
                <form method="POST">
                    <input type="hidden" name="clear" value="true">
                    <button type="submit" class="clear-btn">Clear All Tasks</button>
                </form>
            </div>
        </div>
    </body>
    </html>
    '''

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)