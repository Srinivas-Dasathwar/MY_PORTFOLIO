from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings


def home(request):
    return render(request, "index.html")


def contact(request):

    if request.method == "POST":

        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")

        subject = f"Portfolio Contact From {name}"

        body = f"""
Name: {name}

Email: {email}

Message:

{message}
"""

        send_mail(
            subject,
            body,
            settings.EMAIL_HOST_USER,
            [settings.EMAIL_HOST_USER],
        )

        return redirect("home")