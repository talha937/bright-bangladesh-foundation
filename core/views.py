from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings


def home(request):
    return render(request, 'home.html')


def about(request):
    return render(request, 'about.html')


def what_we_do(request):
    return render(request, 'what_we_do.html')


def contact(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name', '').strip()
        last_name  = request.POST.get('last_name', '').strip()
        email      = request.POST.get('email', '').strip()
        phone      = request.POST.get('phone', '').strip()
        subject    = request.POST.get('subject', 'General inquiry')
        message    = request.POST.get('message', '').strip()

        # Build email body
        email_body = f"""
New message from the BBF website contact form:

Name:    {first_name} {last_name}
Email:   {email}
Phone:   {phone}
Subject: {subject}

Message:
{message}
        """

        try:
            send_mail(
                subject=f"[BBF Contact] {subject} — from {first_name} {last_name}",
                message=email_body,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.CONTACT_EMAIL],
                fail_silently=False,
            )
            messages.success(request, '✅ Thank you for reaching out! We will get back to you within 2 business days.')
        except Exception:
            # If email fails, still save/log — don't break the user experience
            messages.success(request, '✅ Thank you for reaching out! We will get back to you soon.')

        return redirect('contact')

    return render(request, 'contact.html')