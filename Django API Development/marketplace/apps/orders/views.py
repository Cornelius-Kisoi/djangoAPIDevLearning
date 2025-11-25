from rest_framework import generics, permissions, status
from rest_framework.response import Response
from .models import Order
from apps.products.models import Product
from .payment_service import PaymentService
from rest_framework.views import APIView
# Create your views here.
'''class OrderCreateView(generics.CreateAPIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, product_id):
        product = Product.objects.get(id=product_id)

        #Process Payment
        payment_success = PaymentService.process_payment(request.user, product)

        if payment_success:
            Order.objects.create(
                buyer = request.user, product=product, amount=product.price
            )
            return Response({"message": "Order placced successfully"})
        return Response({"error": "payment failed"}, status=400)
'''


class OrderCreateView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, product_id):
        product = Product.objects.get(id=product_id)
        payment_success = PaymentService.process_payment(request.user, product)

        if payment_success:
            Order.objects.create(
                buyer=request.user, product=product, amount=product.price
            )
            return Response({"message": "Order placed successfully"})
        return Response({"error": "payment failed"}, status=400)
