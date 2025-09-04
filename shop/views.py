import uuid
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.conf import settings
from .models import Order
from .forms import ContactForm

@login_required
def place_order(request):
    """Simulate placing an order"""
    if request.method == "POST":
        # Normally, items & amount come from cart
        order = Order.objects.create(
            user=request.user,
            order_id=str(uuid.uuid4())[:8].upper(),  # short random ID
            total_amount=2500.00,  # example amount
        )

        # Send confirmation email
        subject = f"Order Confirmation - {order.order_id}"
        message = f"""
        Hi {request.user.username},

        Thank you for your order!

        Order ID: {order.order_id}
        Total Amount: ₹{order.total_amount}

        We will notify you when your order is shipped.
        """
        send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [request.user.email])

        return render(request, "shop/order_success.html", {"order": order})

    return render(request, "shop/place_order.html")


def contact_us(request):
    """Contact form for customer queries"""
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            subject = f"Customer Query from {form.cleaned_data['name']}"
            message = f"From: {form.cleaned_data['email']}\n\n{form.cleaned_data['message']}"
            send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [settings.ADMIN_EMAIL])
            return render(request, "shop/contact_success.html")
    else:
        form = ContactForm()

    return render(request, "shop/contact_us.html", {"form": form})
