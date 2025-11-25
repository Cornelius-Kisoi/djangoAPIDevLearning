from django.urls import path
from .views import OrderCreateView

urlpatterns = [
    path("buy/<int:product_id>/", OrderCreateView.as_view()),
]