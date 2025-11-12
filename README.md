# Flask Stripe Checkout Example

A simple and secure example project showing how to integrate **Flask (Python)** with **Stripe Checkout**.  
It demonstrates how to create a checkout session and redirect the user to Stripe’s hosted payment page.

---

## Features

- Product page with a working **Checkout** button  
- **Stripe Checkout** integration (Test Mode)  
- Automatic redirection to:
  - ✅ `success.html` after successful payment  
  - ❌ `cancel.html` if the user cancels
- Uses **.env** for secret key management (safe for GitHub)  
- Clean structure, ideal for learning or production adaptation  

---

## Project Structure

```
Online_Shop/
├─ public/
│ ├─ checkout.html
│ ├─ success.html
│ ├─ cancel.html
│ └─ style.css
├─ server.py
├─ .env.example
├─ .gitignore
└─ requirements.txt


```

## Install dependencies

pip install -r requirements.txt


## Create the .env file

STRIPE_SECRET_KEY=sk_test_your_own_key_here
PRICE_ID=price_your_own_price_here

⚠️ Important:
Never commit your real sk_test_... or sk_live_... keys.
Use .env.example as a reference and keep .env in .gitignore.

## Run the server

python server.py

Then open your browser and go to:

http://localhost:4242


You’ll see the product page and can click Checkout to open the Stripe test checkout page.

## Create a Product and Price in Stripe

Go to https://dashboard.stripe.com/test/products

Click Add product

Enter a name and price

Copy the Price ID

Paste it into your .env under PRICE_ID