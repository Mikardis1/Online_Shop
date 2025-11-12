from flask import Flask, redirect
import stripe

# Obtain your API_KEY AND REPLACE HERE from https://dashboard.stripe.com/login?redirect=%2Ftest%2Fapikeys
stripe.api_key = '************************************************************'

app = Flask(__name__,
            static_url_path='',
            static_folder='public')

YOUR_DOMAIN = 'http://localhost:4242'


@app.route('/create-checkout-session', methods=['POST'])
def create_checkout_session():
    try:
        checkout_session = stripe.checkout.Session.create(
            line_items=[
                {
                    'price': '*****************************', # Replace for your PRICE_ID of the specific product on https://dashboard.stripe.com/acct_1SSMlE7cSwrvL6o2/test/products?active=true
                    'quantity': 1,
                },
            ],
            mode='payment',
            success_url=YOUR_DOMAIN + '/success.html',
            cancel_url=YOUR_DOMAIN + '/cancel.html',
        )
    except Exception as e:
        return str(e)

    return redirect(checkout_session.url, code=303)

@app.route('/')
def index():
    return app.send_static_file('checkout.html')

if __name__ == '__main__':
    app.run(port=4242)
