# Импорт Flask для веб-сервера и функций для обработки запросов/рендеринга/отправки файлов
from flask import Flask, request, render_template, send_file
# Импорт библиотеки qrcode для генерации QR-кодов
import qrcode
# Импорт BytesIO для работы с изображением в памяти (без сохранения на диск)
from io import BytesIO

# Создание экземпляра Flask-приложения
app = Flask(__name__)

# Маршрут главной страницы: GET — показать форму, POST — сгенерировать QR-код
@app.route("/", methods=["GET", "POST"])
def index():
    # Если пользователь отправил форму (POST-запрос)
    if request.method == "POST":
        # Получаем текст/ссылку из поля формы
        data = request.form.get("data", "")
        # Проверяем, что поле не пустое
        if not data:
            return render_template("index.html", error="Введите текст или ссылку")
        # Генерируем QR-код из введённых данных
        img = qrcode.make(data)
        # Создаём буфер в памяти для сохранения PNG-изображения
        buf = BytesIO()
        img.save(buf, format="PNG")
        # Возвращаемся в начало буфера для отправки файла
        buf.seek(0)
        # Отправляем PNG-изображение пользователю
        return send_file(buf, mimetype="image/png")
    # GET-запрос — просто показываем страницу с формой
    return render_template("index.html")

# Запуск приложения при прямом вызове скрипта
if __name__ == "__main__":
    app.run(debug=True)
