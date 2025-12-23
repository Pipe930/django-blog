from django.core.mail import send_mail
from django.conf import settings

def send_otp_email(user, code):
    send_mail(
        subject="Código de verificación",
        message=f"Tu código OTP es: {code}\nExpira en 5 minutos.",
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[user.email],
        fail_silently=False,
    )
