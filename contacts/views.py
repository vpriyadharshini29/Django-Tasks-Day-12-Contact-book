from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from .forms import ContactForm, FeedbackForm
from .models import Contact

def add_contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("contact_list")
    else:
        form = ContactForm()
    return render(request, "contacts/add_contact.html", {"form": form})

def contact_list(request):
    contacts = Contact.objects.all()
    return render(request, "contacts/contact_list.html", {"contacts": contacts})

def feedback(request):
    if request.method == "POST":
        form = FeedbackForm(request.POST)
        if form.is_valid():
            subject = f"Feedback from {form.cleaned_data['name']}"
            message = form.cleaned_data["message"]
            sender = form.cleaned_data["email"]

            send_mail(
                subject,
                message,
                sender,
                [settings.ADMIN_EMAIL],
                fail_silently=False,
            )
            return render(request, "contacts/thanks.html")
    else:
        form = FeedbackForm()
    return render(request, "contacts/feedback.html", {"form": form})
