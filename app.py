from flask import Flask, render_template, request

app = Flask(__name__)

USERS = [
    {"id": 1, "name": "Иван Петров", "age": 25, "department": "Разработка"},
    {"id": 2, "name": "Мария Сидорова", "age": 30, "department": "Дизайн"},
    {"id": 3, "name": "Алексей Иванов", "age": 22, "department": "Тестирование"},
    {"id": 4, "name": "Елена Смирнова", "age": 28, "department": "Маркетинг"},
    {"id": 5, "name": "Дмитрий Кузнецов", "age": 35, "department": "Аналитика"}
]

# ЗАДАНИЕ 2: Главная страница с формой
@app.route('/')
def index():
    """Отображает главную страницу с формой ввода имени"""
    return render_template('index.html')

@app.route('/greet', methods=['POST'])
def greet_user():
    """Обрабатывает форму и возвращает приветствие"""
    name = request.form.get('name', 'Гость')
    return f'''
    <div style="padding: 20px; font-family: Arial;">
        <h1>👋 Привет, {name}!</h1>
        <p>Форма успешно обработана!</p>
        <p><a href="/">← Вернуться на главную</a></p>
        <p><a href="/table">📊 Посмотреть таблицу пользователей</a></p>
    </div>
    '''

# ЗАДАНИЕ 4: Страница с таблицей данных
@app.route('/table')
def show_table():
    return render_template('table.html', users=USERS)


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
