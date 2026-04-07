from flask import Flask, request, jsonify
from flask_cors import CORS
from brain import process_command

app = Flask(__name__)
CORS(app)

@app.route('/ask', methods=['POST'])
def ask():
    data = request.get_json()
    query = data.get('query', '')
    print("User asked:", query)
    reply = process_command(query)
    return jsonify({'reply': reply})

if __name__ == '__main__':
    app.run(debug=True)
