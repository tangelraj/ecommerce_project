from django.urls import path
from . import views

urlpatterns = [
    path("order/", views.place_order, name="place_order"),
    path("contact/", views.contact_us, name="contact_us"),
]
