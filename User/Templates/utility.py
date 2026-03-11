from django.db import models
from datetime import date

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


    from datetime import date
from .models import tbl_addwaranty

def check_warranty_status():
    today = date.today()
    warranties = tbl_addwaranty.objects.all()

    warranty_data = []

    for warranty in warranties:

        days_remaining = (warranty.addwanranty_todate - today).days

        if days_remaining < 0:
            warranty.warranty_status = "Expired"
            alert = "Warranty Expired"

        elif days_remaining <= 30:
            warranty.warranty_status = "Expiring Soon"
            alert = f"Warranty expiring in {days_remaining} days"

        else:
            warranty.warranty_status = "Active"
            alert = f"{days_remaining} days remaining"

        warranty.save()

        warranty_data.append({
            "product": warranty.addwanranty_product,
            "expiry_date": warranty.addwanranty_todate,
            "days_remaining": days_remaining,
            "status": warranty.warranty_status,
            "alert": alert
        })

    return warranty_data

def warranty_dashboard(request):

    warranty_info = check_warranty_status()

    return render(request,"User/WarrantyDashboard.html",{
        "warranties": warranty_info
    })