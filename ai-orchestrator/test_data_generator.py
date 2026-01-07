"""
Purpose:
Generate sample API test data for finance-style systems.
This is NOT dummy code. This will evolve into AI-driven data later.
"""

import random
import uuid

def generate_payment():
    return {
        "transactionId": str(uuid.uuid4()),
        "amount": round(random.uniform(1.00, 5000.00), 2),
        "currency": "USD",
        "status": random.choice(["APPROVED", "DECLINED"]),
        "paymentMethod": random.choice(["CARD", "ACH"]),
    }

if __name__ == "__main__":
    for i in range(5):
        print(generate_payment())
