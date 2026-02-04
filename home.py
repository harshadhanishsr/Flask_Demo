from flask import Flask,jsonify

home = Flask(__name__)

@home.route("/")

def release():
    return jsonify(message="Welcome to the Home dfjdf refjlPage!")


if __name__ == "__main__":
    home.run(debug=True)