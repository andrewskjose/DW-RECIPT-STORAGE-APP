from django.shortcuts import render,redirect
from Guest.models import *
from Seller.models import *
from User.models import *
# Create your views here.
def MyProfile(request):
        seller=tbl_seller.objects.get(id= request.session['sid'])
        return render(request,'Seller/MyProfile.html',{'seller':seller})

def Homepage(request):
        data=tbl_seller.objects.get(id= request.session['sid'])
        return render(request,'Seller/HomePage.html',{'seller':data})

def EditProfile(request):
        editdata=tbl_seller.objects.get(id= request.session['sid'])
        if request.method=='POST':
                Name=request.POST.get('txt_name')
                Email=request.POST.get('txt_email')
                Contact=request.POST.get('txt_contact')
                Address=request.POST.get('txt_address')
                editdata.seller_name=Name
                editdata.seller_email=Email
                editdata.seller_contact=Contact
                editdata.seller_address=Address
                editdata.save()
                return render(request,'Seller/EditProfile.html',{'msg':"Profile Updated"})
        else:
                return render(request,'Seller/Editprofile.html',{'seller':editdata})


def ChangePassword(request):
        changedata=tbl_seller.objects.get(id=request.session['sid'])
        dbpass=changedata.seller_password
        if request.method=='POST':
                OldPassword=request.POST.get('txt_oldpassword')
                NewPassword=request.POST.get('txt_newpassword')
                ReTypePassword=request.POST.get('txt_retypepassword')
                if OldPassword==dbpass:
                        if NewPassword==ReTypePassword:
                                changedata.seller_password=NewPassword
                                changedata.save()
                                return render(request,'Seller/ChangePassword.html',{'msg':"Password Changed"})
                        else:  
                                return render(request,'Seller/ChangePassword.html',{'msg':"Password Not Match"})
                else:      
                        return render(request,'Seller/ChangePassword.html',{'msg':"Incorrect Current Password"})
        else:
                return render(request,'Seller/ChangePassword.html',{'seller':changedata})

def AddProduct(request):
        sellerdata=tbl_seller.objects.get(id= request.session['sid'])
        pdata=tbl_product.objects.filter(seller=request.session['sid'])
        if request.method=='POST':
                Name=request.POST.get('txt_name')
                Photo=request.FILES.get('txt_photo')
                Description=request.POST.get('txt_description')
                Amount=request.POST.get('txt_amount')
                tbl_product.objects.create(product_name=Name,product_amount=Amount,product_description=Description,product_photo=Photo,seller=sellerdata)
                return render(request,'Seller/AddProduct.html',{'msg':"Product Added"})
        else:
                return render(request,'Seller/AddProduct.html',{'pdata':pdata})

def deleteproduct(request,did):
        tbl_product.objects.get(id=did).delete()        
        return redirect('Seller:AddProduct')

def editproduct(request,eid):
        editdata=tbl_product.objects.get(id=eid)
        pdata=tbl_product.objects.filter(seller=request.session['sid'])
        oldphoto=editdata.product_photo
        if request.method=='POST':
                Name=request.POST.get('txt_name')
                Photo=request.FILES.get('txt_photo')
                Description=request.POST.get('txt_description')
                Amount=request.POST.get('txt_amount')
                editdata.product_name=Name
                editdata.product_description=Description
                editdata.product_amount=Amount
                if Photo:
                        editdata.product_photo=Photo
                else:
                        editdata.product_photo=oldphoto
                editdata.save()
                return render(request,'Seller/AddProduct.html',{'msg':"Product Updated"})
        else:
                return render(request,'Seller/AddProduct.html',{'editdata':editdata,'pdata':pdata})
        
def manage(request,pid):
        sellerdata=tbl_seller.objects.get(id= request.session['sid'])
        stock=tbl_productmanagement.objects.all()
        pdata=tbl_product.objects.get (id=pid)
        if request.method=='POST':
                Quantity=request.POST.get('txt_quantity')
                Amount=request.POST.get('txt_amount')
                tbl_productmanagement.objects.create(ProductManagement_quantity=Quantity,ProductManagement_amount=Amount,product=pdata)                
                return render(request,'Seller/ProductManagement.html',{'msg':"Product Added","pid":pid})
        else:
                return render(request,'Seller/ProductManagement.html',{'pdata':pdata,'stock':stock,"pid":pid})


def FeedBack(request):
        # viewfeedback=tbl_feedback.objects.all()
        if request.method=='POST':
                title=request.POST.get('txt_content')
                tbl_feedback.objects.create(seller=tbl_seller.objects.get(id=request.session['sid']),feedback_content= title)
                return render(request,'seller/AddFeedBack.html',{'msg':"FeedBack Added"})
        else:
                return render(request,'seller/AddFeedBack.html')
def delete(request,id,pid):
        tbl_productmanagement.objects.get(id=id).delete()
        return render(request,'Seller/ProductManagement.html',{'msg':"Product Deleted","pid":pid})



