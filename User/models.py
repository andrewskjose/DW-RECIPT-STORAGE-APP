from django.db import models
from Guest.models import *
from Seller.models import *
# Create your models here.
class tbl_addwaranty(models.Model):
    STATUS_CHOICES = (
        ('Active', 'Active'),
        ('Expiring Soon', 'Expiring Soon'),
        ('Expired', 'Expired'),
    )

    addwanranty_date = models.DateField(auto_now_add=True)
    addwanranty_todate = models.DateField()
    addwanranty_purchasedate = models.DateField()
    addwanranty_product = models.CharField(max_length=30)
    addwanranty_description = models.CharField(max_length=30)
    addwanranty_file = models.FileField(upload_to="Assets/Warranty/File")
    addwanranty_productbill = models.FileField(upload_to="Assets/Bill/File")
    addwanranty_productdetails = models.CharField(max_length=30)
    addwanranty_sellerinfo = models.CharField(max_length=30)
    warranty_status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Active")

    user = models.ForeignKey(tbl_user, on_delete=models.CASCADE)
    typeid = models.ForeignKey(tbl_type, on_delete=models.CASCADE)

class tbl_complaint(models.Model):
    complaint_date=models.DateField(auto_now_add=True)
    complaint_title=models.CharField(max_length=30)
    complaint_content=models.CharField(max_length=30)
    complaint_replay=models.CharField(max_length=30)
    complaint_status=models.IntegerField(default=0)
    user=models.ForeignKey(tbl_user,on_delete=models.CASCADE,null=True)
    seller=models.ForeignKey(tbl_seller,on_delete=models.CASCADE,null=True)

class tbl_feedback(models.Model):
    feedback_content=models.CharField(max_length=30)    
    user=models.ForeignKey(tbl_user,on_delete=models.CASCADE,null=True)
    seller=models.ForeignKey(tbl_seller,on_delete=models.CASCADE,null=True)

class tbl_recipts(models.Model):
    recipts_date=models.DateField(auto_now_add=True)
    recipts_getdate=models.DateField(auto_now_add=True)
    recipts_description=models.CharField(max_length=30)
    recipts_file=models.FileField(upload_to="Assets/Recipt")
    user=models.ForeignKey(tbl_user,on_delete=models.CASCADE)
    typeid=models.ForeignKey(tbl_type,on_delete=models.CASCADE)