from django.db import models
import datetime

# Create your models here.
# Бүтээгдэхүүний ангилал
class Category(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

    class Meta:
        # Админ талбарт олон тооны нэрийг зааж өгнө
        verbose_name_plural = "categories"


class Customer(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True, max_length=100)
    phone = models.CharField(max_length=8)  # Утасны дугаар
    password = models.CharField(max_length=128)  # Хэрэглэгч...

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, default=1)
    description = models.TextField(blank=True, max_length=500, default="", null=True)
    # media файлуудыг хадгалах зориулалттай ImageField, upload_to параметр нь файлууды...
    image = models.ImageField(upload_to='uploads/product/', blank=True, null=True)

    def __str__(self):
        return self.name

class Order(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    order_date = models.DateTimeField(default=datetime.datetime.now)
    # цахим бүтээгдэхүүн бол хоосон байх боломжтой, физик бүтээгдэхүүн бол заавал бөглөх шаардлагатай
    address = models.CharField(max_length=255, default="", blank=True)
    phone = models.CharField(max_length=8, default="", blank=True)
    status = models.BooleanField(default=False)  # Захиалгын төлөв (False - шинэ захиалга, True - гүйцэтгэсэн захиалга)

    def __str__(self):
        return f"{self.product} - {self.quantity}"
