import os
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

BOT_TOKEN = os.environ.get("BOT_TOKEN")
ADMIN_CHAT_ID = os.environ.get("ADMIN_CHAT_ID")

@app.route("/")
def home():
    return "Dental clinic server is running!"

@app.route("/api/booking", methods=["POST"])
def booking():
    data = request.json or {}

    name = data.get("name", "")
    phone = data.get("phone", "")
    service = data.get("service", "")
    date = data.get("date", "")
    time = data.get("time", "")
    comment = data.get("comment", "")

    if not all([name, phone, service, date, time]):
        return jsonify({"error": "Заполните обязательные поля"}), 400

    message = (
        "🦷 НОВАЯ ЗАЯВКА НА ПРИЁМ\n\n"
        f"Имя: {name}\n"
        f"Телефон: {phone}\n"
        f"Услуга: {service}\n"
        f"Дата: {date}\n"
        f"Время: {time}\n"
        f"Комментарий: {comment}"
    )

    if not BOT_TOKEN or not ADMIN_CHAT_ID:
        return jsonify({"error": "Сервер ещё не настроен"}), 500

    response = requests.post(
        f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
        json={"chat_id": ADMIN_CHAT_ID, "text": message},
        timeout=15
    )

    if not response.ok:
        return jsonify({"error": "Не удалось отправить заявку"}), 500

    return jsonify({"success": True})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
