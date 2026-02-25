import stripe
from django.conf import settings

stripe.api_key = settings.STRIPE_SECRET_KEY

# PRICE_LOOKUP = {
#     ("package-1", "monthly"): "price_1RoY9VRfX6BK6Cwps0rAdYAc",
#     ("package-1", "yearly"): "price_1RoYAfRfX6BK6CwpvoVvynJt",
#     ("package-2", "monthly"): "price_1RoYC2RfX6BK6CwpO51ZAqOO",
#     ("package-2", "yearly"): "price_1RoYDARfX6BK6CwpAGo7t0yB",
# }

# clients real payment packages 
# PRICE_LOOKUP = {
#     ("package-1", "monthly"): "price_1RrkFc5izR1x5g2e1F2RTDBG",
#     ("package-1", "yearly"): "price_1RrkH25izR1x5g2ePuDGeeEc",
#     ("package-2", "monthly"): "price_1RrkKF5izR1x5g2eDphYedWD",
#     ("package-2", "yearly"): "price_1RrkLo5izR1x5g2eGfs6QAjB",
# }
# clients test payment packages 
PRICE_LOOKUP = {
    ("package-1", "monthly"): "price_1RrosJ5ItWtJQi02BeR4YDfi",
    ("package-1", "yearly"): "price_1Rrosi5ItWtJQi024keZy2Px",
    ("package-2", "monthly"): "price_1RrorI5ItWtJQi02ZozF7Q48",
    ("package-2", "yearly"): "price_1Rrorp5ItWtJQi02SbYn5YwA",
}

def create_checkout_session(user, package, billing):
    price_id = PRICE_LOOKUP[(package, billing)]
    package_number = 1 if package == "package-1" else 2
    customer = stripe.Customer.create(email=user.email)
    session = stripe.checkout.Session.create(
        customer=customer.id,
        line_items=[{"price": price_id, "quantity": 1}],
        mode="subscription",
        success_url=f"http://localhost:5173/payment/true/{package_number}",
        cancel_url="http://127.0.0.1:8000/api/subscription/cancel/",
    )
    return session.url
