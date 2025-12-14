from flask import Flask
import random

app = Flask(__name__)

# Расширенный список случайных интересных статей из Википедии
WIKI_ARTICLES_LEFT = [
    {
        "title": "Эффект бабочки",
        "summary": "Идея о том, что малое изменение может привести к большим последствиям в сложных системах.",
        "link": "https://ru.wikipedia.org/wiki/Эффект_бабочки",
        "color": "#00ff99"
    },
    {
        "title": "Квантовая запутанность",
        "summary": "Явление, при котором пары или группы частиц становятся взаимосвязанными.",
        "link": "https://ru.wikipedia.org/wiki/Квантовая_запутанность",
        "color": "#00ccff"
    },
    {
        "title": "Парадокс Монти Холла",
        "summary": "Задача-парадокс из теории вероятностей, демонстрирующая неинтуитивный результат.",
        "link": "https://ru.wikipedia.org/wiki/Парадокс_Монти_Холла",
        "color": "#ff00ff"
    },
    {
        "title": "Фракталы",
        "summary": "Сложные структуры, обладающие свойством самоподобия на разных масштабах.",
        "link": "https://ru.wikipedia.org/wiki/Фрактал",
        "color": "#ffff00"
    },
    {
        "title": "Теория относительности",
        "summary": "Физическая теория, описывающая гравитацию как искривление пространства-времени.",
        "link": "https://ru.wikipedia.org/wiki/Теория_относительности",
        "color": "#ff6600"
    },
    {
        "title": "Чёрные дыры",
        "summary": "Области пространства-времени, гравитация которых настолько сильна, что ничего не может из них выйти.",
        "link": "https://ru.wikipedia.org/wiki/Чёрная_дыра",
        "color": "#ff9900"
    },
    {
        "title": "Искусственный интеллект",
        "summary": "Раздел информатики, посвящённый созданию систем, способных выполнять задачи, требующие интеллекта.",
        "link": "https://ru.wikipedia.org/wiki/Искусственный_интеллект",
        "color": "#99ff00"
    }
]

WIKI_ARTICLES_RIGHT = [
    {
        "title": "ДНК",
        "summary": "Молекула, несущая генетическую информацию у всех живых организмов.",
        "link": "https://ru.wikipedia.org/wiki/ДНК",
        "color": "#00ccff"
    },
    {
        "title": "Большой взрыв",
        "summary": "Космологическая модель, описывающая начальное состояние и развитие Вселенной.",
        "link": "https://ru.wikipedia.org/wiki/Большой_взрыв",
        "color": "#ff00ff"
    },
    {
        "title": "Генная инженерия",
        "summary": "Технология прямого вмешательства в геном организма.",
        "link": "https://ru.wikipedia.org/wiki/Генная_инженерия",
        "color": "#00ff99"
    },
    {
        "title": "Космическое микроволновое фоновое излучение",
        "summary": "Реликтовое излучение, оставшееся от Большого взрыва.",
        "link": "https://ru.wikipedia.org/wiki/Реликтовое_излучение",
        "color": "#ffff00"
    },
    {
        "title": "Мультивселенная",
        "summary": "Гипотетическая совокупность параллельных вселенных.",
        "link": "https://ru.wikipedia.org/wiki/Мультивселенная",
        "color": "#ff6600"
    },
    {
        "title": "Нейронные сети",
        "summary": "Вычислительные системы, вдохновлённые биологическими нейронными сетями.",
        "link": "https://ru.wikipedia.org/wiki/Нейронная_сеть",
        "color": "#9933ff"
    },
    {
        "title": "Энергия тёмной материи",
        "summary": "Гипотетическая форма энергии, вызывающая ускоренное расширение Вселенной.",
        "link": "https://ru.wikipedia.org/wiki/Тёмная_энергия",
        "color": "#ff3366"
    }
]

@app.route('/')
def home():
    # Случайные статьи (по одной из каждого списка)
    left_article = random.choice(WIKI_ARTICLES_LEFT)
    right_article = random.choice(WIKI_ARTICLES_RIGHT)

    return f'''
    <html>
        <head>
            <title>🌌 Вики-Галактика</title>
            <link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700&family=Roboto:wght@400;700&display=swap" rel="stylesheet">
            <style>
                * {{
                    margin: 0;
                    padding: 0;
                    box-sizing: border-box;
                }}
                body {{
                    font-family: 'Roboto', sans-serif;
                    background: #0a0a1a;
                    color: #00ffff;
                    text-align: center;
                    padding: 20px;
                    min-height: 100vh;
                    background-image: 
                        radial-gradient(2px 2px at 20px 30px, #00ffff, transparent),
                        radial-gradient(2px 2px at 40px 70px, #ff00ff, transparent),
                        radial-gradient(2px 2px at 90px 20px, #ffff00, transparent);
                    background-repeat: repeat;
                    background-size: 150px 150px;
                    animation: bg-scroll 120s linear infinite;
                }}

                @keyframes bg-scroll {{
                    0% {{ background-position: 0 0; }}
                    100% {{ background-position: 150px 150px; }}
                }}

                .container {{
                    max-width: 1400px;
                    margin: 0 auto;
                    padding: 20px;
                    display: flex;
                    flex-wrap: wrap;
                    gap: 25px;
                    justify-content: center;
                }}

                .main-content {{
                    flex: 1;
                    min-width: 500px;
                    max-width: 900px;
                }}

                .sidebar {{
                    flex: 0 0 300px;
                    background: rgba(10, 15, 40, 0.7);
                    border-radius: 15px;
                    border: 1px solid #00ffff;
                    padding: 20px;
                    box-shadow: 0 0 15px rgba(0, 255, 255, 0.2);
                    text-align: left;
                }}

                .card {{
                    background: rgba(0, 255, 255, 0.1);
                    border: 1px solid #00ffff;
                    border-radius: 12px;
                    padding: 15px;
                    margin: 10px 0;
                    transition: all 0.3s;
                    box-shadow: 0 3px 10px rgba(0, 255, 255, 0.1);
                }}

                .card:hover {{
                    transform: translateY(-3px);
                    box-shadow: 0 7px 15px rgba(0, 255, 255, 0.2);
                    background: rgba(0, 255, 255, 0.15);
                }}

                .card-title {{
                    color: #00ccff;
                    font-family: 'Orbitron', sans-serif;
                    margin-bottom: 10px;
                    font-size: 1.3rem;
                    text-shadow: 0 0 5px #00ccff;
                }}

                .card-title-left {{
                    color: {left_article['color']};
                    text-shadow: 0 0 5px {left_article['color']};
                }}

                .card-title-right {{
                    color: {right_article['color']};
                    text-shadow: 0 0 5px {right_article['color']};
                }}

                .card-summary {{
                    color: #a0ffff;
                    font-size: 0.95rem;
                    line-height: 1.5;
                }}

                .card-link {{
                    display: inline-block;
                    margin-top: 10px;
                    color: #00ff99;
                    text-decoration: none;
                    font-weight: bold;
                    font-size: 0.9rem;
                }}

                .card-link:hover {{
                    text-decoration: underline;
                }}

                .main-card {{
                    background: rgba(10, 15, 40, 0.8);
                    border: 1px solid #00ffff;
                    border-radius: 20px;
                    padding: 30px;
                    box-shadow: 0 0 20px rgba(0, 255, 255, 0.3),
                                0 0 40px rgba(255, 0, 255, 0.2);
                    backdrop-filter: blur(10px);
                    margin-bottom: 20px;
                }}

                h1 {{
                    font-family: 'Orbitron', sans-serif;
                    font-size: 3.5rem;
                    color: #00ff99;
                    text-shadow: 0 0 15px #00ff99, 0 0 30px #00ff99;
                    margin-bottom: 20px;
                    letter-spacing: 2px;
                }}

                h2 {{
                    font-family: 'Orbitron', sans-serif;
                    color: #ff00ff;
                    font-size: 2rem;
                    margin: 30px 0 20px;
                    text-shadow: 0 0 10px #ff00ff;
                }}

                h3 {{
                    color: #00ccff;
                    font-family: 'Orbitron', sans-serif;
                    font-size: 1.5rem;
                    margin: 25px 0 15px;
                    text-shadow: 0 0 8px rgba(0, 204, 255, 0.4);
                }}

                p {{
                    font-size: 1.3rem;
                    line-height: 1.8;
                    margin: 15px 0;
                    color: #a0ffff;
                }}

                .wiki-links {{
                    margin-top: 40px;
                    font-size: 1.3rem;
                }}

                .wiki-link {{
                    display: inline-block;
                    margin: 8px;
                    padding: 12px 18px;
                    color: #00ccff;
                    text-decoration: none;
                    border-radius: 12px;
                    background: rgba(0, 200, 255, 0.1);
                    transition: all 0.3s;
                    font-weight: 600;
                    border: 1px solid rgba(0, 200, 255, 0.3);
                }}

                .wiki-link:hover {{
                    background: rgba(0, 255, 255, 0.3);
                    color: #ffffff;
                    transform: scale(1.05);
                    box-shadow: 0 5px 15px rgba(0, 255, 255, 0.2);
                    border-color: rgba(0, 255, 255, 0.6);
                }}

                .resource-grid {{
                    display: grid;
                    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
                    gap: 15px;
                    margin-top: 20px;
                }}

                .resource-card {{
                    background: rgba(0, 204, 255, 0.08);
                    border: 1px solid rgba(0, 204, 255, 0.2);
                    border-radius: 10px;
                    padding: 15px;
                    transition: all 0.3s;
                }}

                .resource-card:hover {{
                    background: rgba(0, 204, 255, 0.15);
                    transform: translateY(-5px);
                    box-shadow: 0 10px 20px rgba(0, 204, 255, 0.1);
                }}

                .resource-title {{
                    color: #00ccff;
                    font-weight: bold;
                    margin-bottom: 8px;
                    font-size: 1.1rem;
                }}

                .resource-desc {{
                    color: #a0ffff;
                    font-size: 0.9rem;
                    line-height: 1.5;
                }}

                .resource-link {{
                    display: block;
                    margin-top: 10px;
                    color: #00ff99;
                    text-decoration: none;
                    font-weight: bold;
                    font-size: 0.9rem;
                }}

                .resource-link:hover {{
                    text-decoration: underline;
                }}

                .footer {{
                    margin-top: 50px;
                    font-size: 1rem;
                    color: #888;
                    font-style: italic;
                    width: 100%;
                    text-align: center;
                }}

                .neon-glow {{
                    color: #ff00ff;
                    text-shadow: 0 0 5px #ff00ff, 0 0 10px #ff00ff, 0 0 20px #ff00ff;
                    font-weight: bold;
                }}

                @media (max-width: 768px) {{
                    .container {{
                        flex-direction: column;
                    }}
                    .sidebar {{
                        flex: 1;
                        min-width: 100%;
                    }}
                    .main-content {{
                        min-width: 100%;
                    }}
                    h1 {{ font-size: 2.5rem; }}
                    h2 {{ font-size: 1.7rem; }}
                    .main-card {{ padding: 20px; }}
                }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="sidebar">
                    <h2 style="text-align: center; color: #00ffff; margin-bottom: 20px;">📚 Наука и технологии</h2>
                    <div class="card">
                        <div class="card-title card-title-left">{left_article['title']}</div>
                        <div class="card-summary">{left_article['summary']}</div>
                        <a href="{left_article['link']}" target="_blank" class="card-link">→ Читать в Википедии</a>
                    </div>
                    <div style="color: #888; font-size: 0.8rem; margin-top: 15px; text-align: center;">
                        Статьи обновляются при каждом обновлении страницы
                    </div>
                </div>

                <div class="main-content">
                    <div class="main-card">
                        <h1>🚀 Добро пожаловать в <span class="neon-glow">Вики-Галактику</span>!</h1>
                        <p>Здесь знания не ограничены одной планетой — мы покоряем <strong>космос знаний</strong> 🌍✨</p>

                        <div class="wiki-links">
                            <h2>🪐 Языковые миры Википедии</h2>
                            <div style="display: flex; flex-wrap: wrap; justify-content: center;">
                                <a href="https://ru.wikipedia.org" target="_blank" class="wiki-link">🇷🇺 Русская</a>
                                <a href="https://en.wikipedia.org" target="_blank" class="wiki-link">🇬🇧 Английская</a>
                                <a href="https://de.wikipedia.org" target="_blank" class="wiki-link">🇩🇪 Немецкая</a>
                                <a href="https://fr.wikipedia.org" target="_blank" class="wiki-link">🇫🇷 Французская</a>
                                <a href="https://es.wikipedia.org" target="_blank" class="wiki-link">🇪🇸 Испанская</a>
                                <a href="https://ja.wikipedia.org" target="_blank" class="wiki-link">🇯🇵 Японская</a>
                                <a href="https://zh.wikipedia.org" target="_blank" class="wiki-link">🇨🇳 Китайская</a>
                                <a href="https://ar.wikipedia.org" target="_blank" class="wiki-link">🇦🇪 Арабская</a>
                                <a href="https://hi.wikipedia.org" target="_blank" class="wiki-link">🇮🇳 Хинди</a>
                                <a href="https://pt.wikipedia.org" target="_blank" class="wiki-link">🇵🇹 Португальская</a>
                            </div>
                            
                            <h3>🔬 Научные ресурсы и библиотеки</h3>
                            <div class="resource-grid">
                                <div class="resource-card">
                                    <div class="resource-title">arXiv.org</div>
                                    <div class="resource-desc">Открытая библиотека научных статей по физике, математике, CS и другим.</div>
                                    <a href="https://arxiv.org" target="_blank" class="resource-link">→ Перейти на arXiv.org</a>
                                </div>
                                <div class="resource-card">
                                    <div class="resource-title">ScienceDirect</div>
                                    <div class="resource-desc">Огромная база научных статей и журналов от Elsevier.</div>
                                    <a href="https://www.sciencedirect.com" target="_blank" class="resource-link">→ Перейти на ScienceDirect</a>
                                </div>
                                <div class="resource-card">
                                    <div class="resource-title">NASA</div>
                                    <div class="resource-desc">Официальный сайт НАСА с данными, изображениями и исследованиями космоса.</div>
                                    <a href="https://www.nasa.gov" target="_blank" class="resource-link">→ Перейти на NASA</a>
                                </div>
                                <div class="resource-card">
                                    <div class="resource-title">КиберЛенинка</div>
                                    <div class="resource-desc">Российская открытая научная библиотека с тысячами статей.</div>
                                    <a href="https://cyberleninka.ru" target="_blank" class="resource-link">→ Перейти на КиберЛенинку</a>
                                </div>
                                <div class="resource-card">
                                    <div class="resource-title">Google Scholar</div>
                                    <div class="resource-desc">Поиск по научным статьям, тезисам, книгам и репозиториям.</div>
                                    <a href="https://scholar.google.com" target="_blank" class="resource-link">→ Перейти на Google Scholar</a>
                                </div>
                                <div class="resource-card">
                                    <div class="resource-title">Nature</div>
                                    <div class="resource-desc">Один из ведущих научных журналов в мире.</div>
                                    <a href="https://www.nature.com" target="_blank" class="resource-link">→ Перейти на Nature</a>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>

                <div class="sidebar">
                    <h2 style="text-align: center; color: #00ffff; margin-bottom: 20px;">🌌 Космос и философия</h2>
                    <div class="card">
                        <div class="card-title card-title-right">{right_article['title']}</div>
                        <div class="card-summary">{right_article['summary']}</div>
                        <a href="{right_article['link']}" target="_blank" class="card-link">→ Читать в Википедии</a>
                    </div>
                    <div style="color: #888; font-size: 0.8rem; margin-top: 15px; text-align: center;">
                        Статьи обновляются при каждом обновлении страницы
                    </div>
                </div>
            </div>

            <div class="footer">
                Создано с ❤️ и Python при поддержке GigaCode Chat • <em>Я маяк мудрости в океане невежества</em>
            </div>

            <script>
                // Эффект "мерцания звёзд" в тексте
                setInterval(() => {{
                    const glows = document.querySelectorAll('.neon-glow');
                    glows.forEach(el => {{
                        el.style.opacity = Math.random() * 0.3 + 0.7;
                    }});
                }}, 800);
            </script>
        </body>
    </html>
    '''

# Запуск сервера
if __name__ == '__main__':
    app.run(debug=True)