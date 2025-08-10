from django.urls import path
from .views import CreateCustomerAPIView

urlpatterns = [
    path('register/', CreateCustomerAPIView.as_view(), name='create-customer'),
]
