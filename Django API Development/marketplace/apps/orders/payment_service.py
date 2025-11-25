from django.core.mail import send_mail

class PaymentService:
    @staticmethod
    def process_payment(user, product):
        #dumy logic
        send_email(
            "Payment success", 
            f"You bought {product.title} successfuly!",
            "noreply@market.com",
            [user.email],
        )
        return True