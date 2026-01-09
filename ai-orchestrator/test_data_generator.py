"""
Purpose:
Generate sample API test data for finance-style systems.
This is NOT dummy code. This will evolve into AI-driven data later.
"""

import random
import uuid

def generate_test_data(count: int = 5):
    """Generate sample payment data and print to console"""
    for _ in range(count):
        payment = {
            "transactionId": str(uuid.uuid4()),
            "amount": round(random.uniform(1.00, 5000.00), 2),
            "currency": "USD",
            "status": random.choice(["APPROVED", "DECLINED"]),
            "paymentMethod": random.choice(["CARD", "ACH"]),
        }
        print(payment)

# Allow running standalone
if __name__ == "__main__":
    generate_test_data()
