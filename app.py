from flask import Flask, render_template, request, jsonify
import os

app = Flask(__name__)

# Sample GIF data (in production, this would come from a database)
GIFS = [
    {"id": 1, "title": "Funny Cat", "price": 5.99, "image": "cat.gif"},
    {"id": 2, "title": "Dancing Dog", "price": 4.99, "image": "dog.gif"},
    {"id": 3, "title": "Happy Birthday", "price": 3.99, "image": "birthday.gif"}
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/shop')
def shop():
    return render_template('shop.html', gifs=GIFS)

@app.route('/api/gifs')
def get_gifs():
    return jsonify(GIFS)

@app.route('/api/gif/<int:gif_id>')
def get_gif(gif_id):
    gif = next((gif for gif in GIFS if gif["id"] == gif_id), None)
    if gif:
        return jsonify(gif)
    return jsonify({"error": "GIF not found"}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
