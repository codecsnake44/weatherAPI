from flask import Flask, jsonify, request
from weather import get_weather

app = Flask(__name__)

@app.route('/')
def root():
    return {"message" : "welcome to the weatherAPI..."
    "instructions on how to use it:"
    "- navigate to the '/api/weather' endpoint, and use the '?city=*CITY NAME*'"
    "  parameter to enter a city's name"
    "- this will return the info you are looking for :)"}

@app.route('/api/weather', methods=["GET"])
def weather_endpoint():
    city = request.args.get("city")
    result = get_weather(city)
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug = True)