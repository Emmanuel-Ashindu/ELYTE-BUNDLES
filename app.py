
from flask import Flask, request
import requests
from requests.auth import HTTPBasicAuth

app = Flask(__name__)

# 🔹 Register URLs function
def register_urls():
    consumer_key = "eJgxCMUVqlRetfzjwbjQfGsyM482UAaKiePwyBxFdOlucxlf"
    consumer_secret = "gnby9J8qfwEXuKdMKWIv3ZGBBvCAseTCyfjdyEg9h7inRAQb69eUo5q4GKutlVBT"

    # 1. Get access token
    auth_url = "https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials"
    response = requests.get(auth_url, auth=HTTPBasicAuth(consumer_key, consumer_secret))
    access_token = response.json()["access_token"]

    # 2. Register confirmation & validation URLs
    register_url = "https://sandbox.safaricom.co.ke/mpesa/c2b/v1/registerurl"
    headers = {"Authorization": f"Bearer {access_token}"}
    payload = {
        "ShortCode": "6880186",
        "ResponseType": "Completed",
        "ConfirmationURL": "https://elyte-bundles.onrender.com/mpesa/confirmation",
        "ValidationURL": "https://elyte-bundles.onrender.com/mpesa/validation"
    }
    res = requests.post(register_url, json=payload, headers=headers)
    print(res.json())   # Will show success or error in your logs

# 🔹 Example confirmation endpoint
@app.route('/mpesa/confirmation', methods=['POST'])
def confirmation():
    data = request.get_json()
    print("Confirmation received:", data)
    return {"ResultCode": 0, "ResultDesc": "Accepted"}

# 🔹 Example validation endpoint
@app.route('/mpesa/validation', methods=['POST'])
def validation():
    data = request.get_json()
    print("Validation received:", data)
    return {"ResultCode": 0, "ResultDesc": "Accepted"}

if __name__ == '__main__':
    register_urls()  # <-- this runs once when app starts
    app.run(host='0.0.0.0', port=5000)