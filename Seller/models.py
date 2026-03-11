from django.db import models
from Guest.models import*

# Create your models here.
class tbl_product(models.Model):
    product_name=models.CharField(max_length=30)
    product_amount=models.CharField(max_length=30)
    product_description=models.CharField(max_length=30)
    product_photo=models.FileField(upload_to="Assets\Seller")
    seller=models.ForeignKey(tbl_seller,on_delete=models.CASCADE)

class tbl_productmanagement(models.Model):
    ProductManagement_date=models.DateField(auto_now_add=True)
    ProductManagement_quantity=models.CharField(max_length=30)
    ProductManagement_amount=models.CharField(max_length=30)
    product=models.ForeignKey(tbl_product,on_delete=models.CASCADE) 