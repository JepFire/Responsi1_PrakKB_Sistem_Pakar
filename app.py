from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from expert_system import EconomyExpert
import os

app = Flask(__name__, static_folder='.')
CORS(app)
expert_sys = EconomyExpert()

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/<path:path>')
def static_files(path):
    return send_from_directory('.', path)

@app.route('/api/evaluate', methods=['POST'])
def evaluate():
    try:
        data = request.json
        avg_money = float(data.get('avg_money', 0))
        last_result = data.get('last_result', 'kalah')
        is_last_round = bool(data.get('is_last_round', False))
        lose_streak = int(data.get('lose_streak', 0))
        
        result = expert_sys.evaluate(avg_money, last_result, is_last_round, lose_streak)
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5006)) # Gunakan port 5006 agar tidak bentrok dengan sistem fuzzy
    print(f"CS2 Economy Expert Server running at http://127.0.0.1:{port}")
    app.run(host='0.0.0.0', port=port, debug=True)
