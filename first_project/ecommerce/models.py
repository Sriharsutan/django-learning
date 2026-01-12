from django.db import models

# Create your models here.
# class AllProducts:
#     category: str
#     img: str
#     model_name: str
#     old_price: int
#     new_price: int
#     sale: bool
#     new: bool

class AllProducts(models.Model):
    category = models.CharField(max_length=100)
    img = models.ImageField(upload_to='product_images/')
    model_name = models.CharField(max_length=200)
    old_price = models.IntegerField()
    new_price = models.IntegerField()
    sale = models.BooleanField(default=False)
    new = models.BooleanField(default=False)