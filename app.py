from flask import Flask
app = Flask(__name__)
@app.route('/hello', methods=['GET'])
def hello():
    return 'Hello, World! Grupo: Baruc Nunes, Ana Beatriz Soares, Esdras Uday.'
if __name__ == '__main__':
    app.run(debug=True)