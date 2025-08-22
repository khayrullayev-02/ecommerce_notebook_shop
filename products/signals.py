import requests
from celery.bin.upgrade import settings
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.conf import settings
from .tasks import send_telegram_notification
from .models import Order

# CHAT_ID=settings.CHAT_ID



@receiver(post_save, sender=Order)
def notify_admin(sender, instance, created, **kwargs):
    if created:  # Check if a new record is created
        # Botga xabar kelishi
        token = settings.TELEGRAM_BOT_TOKEN
        chat_id = settings.CHAT_ID
        method = 'sendMessage'
        # XABAR MATNI
        message_text = f"New Order: {instance.id}\n Product: {instance.product.name}\n Quantity {instance.quantity}" +\
                       f"\nClient: {instance.customer.username}\n tel: {instance.phone_number}"

        response = requests.post(
            url=f'https://api.telegram.org/bot{token}/{method}',
            data={'chat_id':chat_id, 'text': message_text}
        ).json()





#
# @receiver(post_save, sender=Order)
# def notify_admin(sender, instance, created, **kwargs):
#     if created:  # Check if a new record is created
#         send_telegram_notification.delay(
#             order_id=instance.id,
#             product_name=instance.product.name,
#             quantity=instance.quantity,
#             customer_username=instance.customer.phone_number,
#             phone_number=instance.phone_number
#         )

