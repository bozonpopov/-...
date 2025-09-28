from flask import Flask

app = Flask(__name__)

#ГС
@app.route('/')
def home():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Глобальное потепление</title>
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }
            body {
                font-family: Arial, sans-serif;
                background: #f0f8ff;
                color: #333;
                line-height: 1.6;
            }
            .header {
                background: linear-gradient(135deg, #2c7873, #4fa49a);
                color: white;
                padding: 2rem;
                text-align: center;
            }
            .nav {
                background: #2c7873;
                padding: 1rem;
                text-align: center;
            }
            .nav a {
                color: white;
                text-decoration: none;
                margin: 0 1rem;
                padding: 0.5rem 1rem;
                border-radius: 5px;
                transition: background 0.3s;
            }
            .nav a:hover {
                background: #4fa49a;
            }
            .container {
                max-width: 1200px;
                margin: 2rem auto;
                padding: 0 2rem;
            }
            .card {
                background: white;
                padding: 2rem;
                margin: 1rem 0;
                border-radius: 10px;
                box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            }
            .stats {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
                gap: 1rem;
                margin: 2rem 0;
            }
            .stat-item {
                background: #e8f4f3;
                padding: 1rem;
                border-radius: 8px;
                text-align: center;
            }
            img {
                max-width: 100%;
                border-radius: 8px;
                margin: 1rem 0;
            }
            .footer {
                background: #2c7873;
                color: white;
                text-align: center;
                padding: 2rem;
                margin-top: 2rem;
            }
        </style>
    </head>
    <body>
        <div class="header">
            <h1>🌍 Глобальное потепление</h1>
            <p>Понимание проблемы и поиск решений</p>
        </div>
        
        <div class="nav">
            <a href="/">Главная</a>
            <a href="/causes">Причины</a>
            <a href="/effects">Последствия</a>
            <a href="/solutions">Решения</a>
        </div>
        
        <div class="container">
            <div class="card">
                <h2>Что такое глобальное потепление?</h2>
                <p>Глобальное потепление — это долгосрочное повышение средней температуры климатической системы Земли.</p>
                <p>Ниже представленна карта последствий потепления в России.</p>
                <img src="https://avatars.mds.yandex.net/get-znatoki/1548967/2a00000188ed2309da7bc4cd7b7fcc46134d/orig" alt="Планета Земля">
            </div>
            
            <div class="stats">
                <div class="stat-item">
                    <h3>+1.1°C</h3>
                    <p>Повышение температуры с 1880 года</p>
                </div>
                <div class="stat-item">
                    <h3>415 ppm</h3>
                    <p>Концентрация CO₂ в атмосфере</p>
                </div>
                <div class="stat-item">
                    <h3>26 см</h3>
                    <p>Подъем уровня моря с 1880 года</p>
                </div>
            </div>
        </div>
        
        <div class="footer">
            <p>Информация преставленна на момент 2024 года</p>
        </div>
    </body>
    </html>
    '''

# Причины
@app.route('/causes')
def causes():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Причины глобального потепления</title>
        <style>
            /* Тот же стиль что на главной */
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body { font-family: Arial; background: #f0f8ff; color: #333; line-height: 1.6; }
            .header { background: linear-gradient(135deg, #2c7873, #4fa49a); color: white; padding: 2rem; text-align: center; }
            .nav { background: #2c7873; padding: 1rem; text-align: center; }
            .nav a { color: white; text-decoration: none; margin: 0 1rem; padding: 0.5rem 1rem; border-radius: 5px; transition: background 0.3s; }
            .nav a:hover { background: #4fa49a; }
            .container { max-width: 1200px; margin: 2rem auto; padding: 0 2rem; }
            .card { background: white; padding: 2rem; margin: 1rem 0; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
            img { max-width: 100%; border-radius: 8px; margin: 1rem 0; }
            .footer { background: #2c7873; color: white; text-align: center; padding: 2rem; margin-top: 2rem; }
        </style>
    </head>
    <body>
        <div class="header">
            <h1>📊 Причины глобального потепления</h1>
        </div>
        
        <div class="nav">
            <a href="/">Главная</a>
            <a href="/causes">Причины</a>
            <a href="/effects">Последствия</a>
            <a href="/solutions">Решения</a>
        </div>
        
        <div class="container">
            <div class="card">
                <h2>Основные причины</h2>
                <ul style="margin-left: 2rem;">
                    <li>Сжигание ископаемого топлива (уголь, нефть, газ)</li>
                    <li>Вырубка лесов</li>
                    <li>Промышленные выбросы</li>
                    <li>Сельское хозяйство</li>
                </ul>
                <img src="https://i.pinimg.com/originals/96/38/40/9638400236364cb1db17e4b99a89c2c8.jpg?nii=t">
            </div>
        </div>
        
        <div class="footer">
            <p>Информация преставленна на момент 2024 года</p>
        </div>
    </body>
    </html>
    '''

# Последствия
@app.route('/effects')
def effects():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Последствия глобального потепления</title>
        <style>
            /* Тот же стиль */
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body { font-family: Arial; background: #f0f8ff; color: #333; line-height: 1.6; }
            .header { background: linear-gradient(135deg, #2c7873, #4fa49a); color: white; padding: 2rem; text-align: center; }
            .nav { background: #2c7873; padding: 1rem; text-align: center; }
            .nav a { color: white; text-decoration: none; margin: 0 1rem; padding: 0.5rem 1rem; border-radius: 5px; transition: background 0.3s; }
            .nav a:hover { background: #4fa49a; }
            .container { max-width: 1200px; margin: 2rem auto; padding: 0 2rem; }
            .card { background: white; padding: 2rem; margin: 1rem 0; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
            img { max-width: 100%; border-radius: 8px; margin: 1rem 0; }
            .footer { background: #2c7873; color: white; text-align: center; padding: 2rem; margin-top: 2rem; }
        </style>
    </head>
    <body>
        <div class="header">
            <h1>⚠️ Последствия глобального потепления</h1>
        </div>
        
        <div class="nav">
            <a href="/">Главная</a>
            <a href="/causes">Причины</a>
            <a href="/effects">Последствия</a>
            <a href="/solutions">Решения</a>
        </div>
        
        <div class="container">
            <div class="card">
                <h2>Основные последствия</h2>
                <ul style="margin-left: 2rem;">
                    <li>Таяние ледников и полярных льдов</li>
                    <li>Повышение уровня моря</li>
                    <li>Экстремальные погодные условия</li>
                    <li>Угроза биоразнообразию</li>
                </ul>
                <img src="https://i.pinimg.com/originals/2c/a3/63/2ca3633e85829de4614a97117a1a1047.jpg">
            </div>
        </div>
        
        <div class="footer">
            <p>Информация преставленна на момент 2024 года</p>
        </div>
    </body>
    </html>
    '''

# Решения
@app.route('/solutions')
def solutions():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Решения проблемы</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body { font-family: Arial; background: #f0f8ff; color: #333; line-height: 1.6; }
            .header { background: linear-gradient(135deg, #2c7873, #4fa49a); color: white; padding: 2rem; text-align: center; }
            .nav { background: #2c7873; padding: 1rem; text-align: center; }
            .nav a { color: white; text-decoration: none; margin: 0 1rem; padding: 0.5rem 1rem; border-radius: 5px; transition: background 0.3s; }
            .nav a:hover { background: #4fa49a; }
            .container { max-width: 1200px; margin: 2rem auto; padding: 0 2rem; }
            .card { background: white; padding: 2rem; margin: 1rem 0; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
            img { max-width: 100%; border-radius: 8px; margin: 1rem 0; }
            .footer { background: #2c7873; color: white; text-align: center; padding: 2rem; margin-top: 2rem; }
        </style>
    </head>
    <body>
        <div class="header">
            <h1>💡 Решения проблемы</h1>
        </div>
        
        <div class="nav">
            <a href="/">Главная</a>
            <a href="/causes">Причины</a>
            <a href="/effects">Последствия</a>
            <a href="/solutions">Решения</a>
        </div>
        
        <div class="container">
            <div class="card">
                <h2>Что мы можем сделать?</h2>
                <ul style="margin-left: 2rem;">
                    <li>Переход на возобновляемую энергию</li>
                    <li>Энергоэффективность</li>
                    <li>Сохранение лесов</li>
                    <li>Устойчивое сельское хозяйство</li>
                </ul>
                <img src="https://images.unsplash.com/photo-1466611653911-95081537e5b7?w=600" alt="Солнечные панели">
            </div>
        </div>
        
        <div class="footer">
            <p>Информация преставленна на момент 2024 года</p>
        </div>
    </body>
    </html>
    '''

if __name__ == '__main__':
    app.run(debug=True)