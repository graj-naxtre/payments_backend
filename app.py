import os
from flask import Flask, request, jsonify
import stripe
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Initialize Flask app
app = Flask(__name__)

# Initialize Stripe with the secret key
stripe.api_key = os.getenv('STRIPE_SECRET_KEY')

@app.route('/create-payment-intent', methods=['POST'])
def create_payment_intent():
    try:
        # Get the amount and currency from the request body
        data = request.get_json()
        amount = data.get('amount')
        currency = data.get('currency')
        
        # Create a PaymentIntent
        payment_intent = stripe.PaymentIntent.create(
            amount=amount,
            currency=currency
        )

        # Send back the client secret
        return jsonify({
            'clientSecret': payment_intent.client_secret
        })
    except Exception as e:
        return jsonify(error=str(e)), 500

# Run the server
if __name__ == '__main__':
    app.run(port=3000)
