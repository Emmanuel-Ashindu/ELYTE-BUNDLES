from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/mpesa/confirmation', methods=['POST'])
def mpesa_confirmation():
    data = request.get_json()
    # Extract payment details
    phone = data.get('MSISDN')
    amount = data.get('TransAmount')
    trx_id = data.get('TransID')

    # TODO: Match amount to bundle package
    # TODO: Call Bingwa Sokoni API to send bundles automatically

    # Respond to Safaricom
    return jsonify({"ResultCode": 0, "ResultDesc": "Accepted"})

@app.route('/')
def home():
    return "Bingwa Sokoni Auto Bundles Server Running!"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)