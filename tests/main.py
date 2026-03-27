from typing import Dict, List
from payment_processor.models import Payment, Transaction
from payment_processor.services import PaymentService

class Main:
    def __init__(self):
        self.payment_service = PaymentService()

    def process_payments(self, payments: List[Payment]) -> Dict[str, List[Transaction]]:
        transactions = {}
        for payment in payments:
            transaction = self.payment_service.process_payment(payment)
            if transaction.id not in transactions:
                transactions[transaction.id] = []
            transactions[transaction.id].append(transaction)
        return transactions

    def main(self):
        payments = [
            Payment(
                amount=10.99,
                currency="USD",
                payment_method="credit_card",
                transaction_id="1234"
            ),
            Payment(
                amount=5.99,
                currency="USD",
                payment_method="credit_card",
                transaction_id="5678"
            ),
        ]
        transactions = self.process_payments(payments)
        for transaction_id, transaction_list in transactions.items():
            print(f"Transaction {transaction_id}:")
            for transaction in transaction_list:
                print(f"  {transaction.status} - {transaction.amount} {transaction.currency}")

if __name__ == "__main__":
    main_app = Main()
    main_app.main()