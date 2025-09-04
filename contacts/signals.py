from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from django.conf import settings
from .models import Contact, NotificationLog

@receiver(post_save, sender=Contact)
def notify_admin_on_new_contact(sender, instance, created, **kwargs):
    if created:
        subject = "📢 New Contact Added"
        message = f"A new contact has been added:\n\nName: {instance.name}\nEmail: {instance.email}\nPhone: {instance.phone}"

        send_mail(
            subject,
            message,
            settings.EMAIL_HOST_USER,
            [settings.ADMIN_EMAIL],
            fail_silently=False,
        )

        NotificationLog.objects.create(subject=subject, message=message)
