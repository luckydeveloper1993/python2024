from flask import Flask, request

app = Flask(__name__)

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return "Нет файла!", 400
    file = request.files['file']
    file.save(f"./uploads/{file.filename}")  # Сохранение файла
    return "Файл загружен!", 200

if __name__ == '__main__':
    app.run(port=8080, debug=True)