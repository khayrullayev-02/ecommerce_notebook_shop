from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=254)

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.IntegerField()

    image = models.ImageField(upload_to='products/', blank=True, null=True)
    category = models.ForeignKey(Category, null=True, on_delete=models.SET_NULL)

    color = models.CharField(max_length=100)
    processor = models.CharField(max_length=200)
    ram = models.CharField(max_length=100)
    storage = models.CharField(max_length=200)
    gpu = models.CharField(max_length=200)
    display_size = models.CharField(max_length=100)
    battery = models.CharField(max_length=100)
    waranty = models.CharField(max_length=100)
    stock = models.IntegerField(default=0)  # ombordagi soni

    def __str__(self):
        return self.name

# omborda mahsulot bormi tekshiradi
    def is_in_stock(self):
        return self.stock > 0

    def reduce_stock(self, quantity):
        if quantity > self.stock:
            return False

        self.stock -= quantity
        self.save()
        return True
# bu bazaga mahsulot olib kelish
    def increase_stock(self, amount):
        self.stock += amount
        self.save()

    class Meta:
        ordering = ['name']

