from django.db import models
from django.conf import settings
from products.models import Product

# Create your models here.

class Orders(models.Model):
    class Status(models.TextChoices):
        PENDING= "pending", "Pending"
        DELEVERED= "delivered", "Delevered"
        CANCELLED= "cancelled", "Canceled"

    customer= models.ForeignKey(
        settings.AUTH_USER_MODEL,
           on_delete=models.CASCADE,
              related_name="orders"   )

    status=models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING,
    )

  
    created_at= models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    

    # def __str__(self):
    #     return self.name

class OrderItems(models.Model):
    order=models.ForeignKey(
        Orders,
        on_delete=models.CASCADE,
        related_name="items"
    )

    product= models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
    )

    quantity= models.PositiveIntegerField()

    def line_total(self):
        return self.product.price * self.quantity

    # def __str__(self):
        #     return self.name