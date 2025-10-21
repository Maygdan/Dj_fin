
from celery import shared_task
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.conf import settings
from django.utils import timezone
from datetime import timedelta
from django.db.models import Q
from .models import Post, User  

@shared_task
def send_weekly_newsletter():
    
    week_ago = timezone.now() - timedelta(days=7)
    new_posts = Post.objects.filter(date__gte=week_ago).order_by('-date')[:10]  

    if not new_posts.exists():
        return "Нет новых постов для рассылки"

    
    users_with_email = User.objects.filter(is_active=True, email__isnull=False).exclude(email='')  

    subject = f"{settings.ACCOUNT_EMAIL_SUBJECT_PREFIX}"
    sent_count = 0
    for user in users_with_email:
        context = {
            'new_posts': new_posts,
            'user': user,
            'site_url': 'http://127.0.0.1:8000' 
        }
        html_message = render_to_string('work/email_newsletter.html', context)
        plain_message = render_to_string('work/email_newsletter.txt', context)

        try:
            send_mail(
                subject,
                plain_message,
                settings.DEFAULT_FROM_EMAIL,
                [user.email],
                html_message=html_message,
                fail_silently=False,
            )
            sent_count += 1
        except Exception as e:
            print(f"Ошибка отправки пользователю {user.email}: {e}")

    return f"Рассылка отправлена {sent_count} пользователям (новых постов: {new_posts.count()})"

