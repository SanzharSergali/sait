from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Праздники Казахстана</title>
    <style>
        body { 
            font-family: sans-serif; 
            background-color: #fafafa; 
            text-align: center; 
            padding-top: 50px; 
        }
        .container { 
            background: white; 
            width: 80%; 
            max-width: 600px; 
            margin: auto; 
            padding: 20px; 
            border-radius: 15px; 
            border: 1px solid #ddd;
        }
        .item { 
            display: inline-block; 
            margin: 10px; 
            cursor: pointer; 
            width: 120px;
        }
        .item img { width: 100%; border-radius: 8px; }
        .item p { font-weight: bold; margin-top: 5px; }
        
        #display { 
            margin-top: 30px; 
            padding: 15px; 
            background: #f0faff; 
            border-radius: 10px; 
            display: none; /* Скрыто, пока не кликнут */
        }
    </style>
</head>
<body>

<div class="container">
    <h1>🇰🇿 Праздники</h1>
    
    <div class="item" onclick="view('🌸 Наурыз', 'Весенний праздник. Время готовить наурыз-коже!')">
        <img src="https://dknews.kz/storage/news/2022-03/IBTkOB4dP1g8G6xVfubPJaoU6PNtLJ0q8GcptTBV.jpg">
        <p>Наурыз</p>
    </div>

    <div class="item" onclick="view('🇰🇿 Республика', 'День принятия декларации о суверенитете.')">
        <img src="https://steppenews.kz/wp-content/uploads/2026/03/img_5848.jpeg">
        <p>25 Октября</p>
    </div>

    <div id="display">
        <h2 id="t"></h2>
        <p id="d"></p>
    </div>
</div>

<script>
    function view(title, desc) {
        document.getElementById('display').style.display = 'block';
        document.getElementById('t').innerHTML = title;
        document.getElementById('d').innerHTML = desc;
    }
</script>

</body>
</html>
"""

@app.route('/')
def main():
    return render_template_string(HTML)

if __name__ == '__main__':
    app.run()