from django.db import models
from products.models import Order
from django.db import models


class Payment(models.Model):
    order = models.ForeignKey(Order, related_name='payments', on_delete=models.CASCADE) # har bir  tolov bitta buyurtma bn bog'lanadi, buyurtma ochsa unga oid tolov ham o'chadi
    stripe_charge_id = models.CharField(max_length=50)  # bu stripe dan kelgan tarzsaksiya ID saqlanadi
    amount = models.DecimalField(max_digits=10, decimal_places=2)  # tolangan pul miqdori 'DECIMALFIELD' ishlatiladi , aniqlik uchun 100000.00 deb chiqqadi
    created_at = models.DateTimeField(auto_now_add=True)


