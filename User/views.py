from django.shortcuts import render, redirect
from Guest.models import *
from User.models import *
from Seller.models import *
from Admin.models import *
from datetime import datetime
from datetime import date


# Create your views here.
def MyProfile(request):
        user=tbl_user.objects.get(id= request.session['uid'])
        return render(request,'User/MyProfile.html',{'user':user})

def Homepage(request):
        data=tbl_user.objects.get(id= request.session['uid'])
        return render(request,'User/HomePage.html',{'user':data,'activeh':'active'})

def FeedBack(request):
        data=tbl_user.objects.get(id= request.session['uid'])
        return render(request,'User/Feedback.html')

def Editprofile(request):
        editdata=tbl_user.objects.get(id= request.session['uid'])
        if request.method=='POST':
                Name=request.POST.get('txt_name')
                Email=request.POST.get('txt_email')
                Contact=request.POST.get('txt_contact')
                Address=request.POST.get('txt_address')
                editdata.user_name=Name
                editdata.user_email=Email
                editdata.user_contact=Contact
                editdata.user_address=Address
                editdata.save()
                return render(request,'User/EditProfile.html',{'msg':"Profile Updated"})
        else:
                return render(request,'User/Editprofile.html',{'user':editdata})

def ExtendWarranty(request):
        return render(request,'User/ExtendWarranty.html')

def ChangePassword(request):
        changedata=tbl_user.objects.get(id=request.session['uid'])
        dbpass=changedata.user_password
        if request.method=='POST':
                OldPassword=request.POST.get('txt_oldpassword')
                NewPassword=request.POST.get('txt_newpassword')
                ReTypePassword=request.POST.get('txt_retypepassword')
                if OldPassword==dbpass:
                        if NewPassword==ReTypePassword:
                                changedata.user_password=NewPassword
                                changedata.save()
                                return render(request,'User/ChangePassword.html',{'msg':"Password Changed"})
                        else:  
                                return render(request,'User/ChangePassword.html',{'msg':"Password Not Match"})
                else:      
                        return render(request,'User/ChangePassword.html',{'msg':"Incorrect Current Password"})
        else:
                return render(request,'User/ChangePassword.html',{'user':changedata})

def ViewProduct(request):
    products=tbl_product.objects.all()
    return render(request,'User/ViewProduct.html',{'pdcts':products})

def Addwarranty(request):
        typedata=tbl_type.objects.all()
        if request.method=='POST':
                productname=request.POST.get('txt_productname')
                productdetails=request.POST.get('txt_productdetails')
                pbill=request.FILES.get('txt_pbill')
                purchasedate=request.POST.get('txt_productdate') 
                warrtodate=request.POST.get('txt_todate')
                wdescription=request.POST.get('txt_description') 
                wfile=request.FILES.get('txt_file') 
                sellerinfo=request.POST.get('txt_sellerinfo')
                typeid=tbl_type.objects.get(id=request.POST.get('txt_type'))
                userid=tbl_user.objects.get(id=request.session['uid'])

                tbl_addwaranty.objects.create(
                                        addwanranty_product=productname,
                                        addwanranty_productdetails=productdetails,
                                        addwanranty_productbill=pbill,
                                        addwanranty_purchasedate=purchasedate,
                                        addwanranty_todate=warrtodate,
                                        addwanranty_description=wdescription,
                                        addwanranty_file=wfile,
                                        addwanranty_sellerinfo=sellerinfo,
                                        user=userid,
                                        typeid=typeid )
                return render(request,'User/AddWarranty.html',{'msg':"Data Inserted"})
        else:
                return render(request,'User/AddWarranty.html',{'typedata':typedata})

def Viewwarranty(request):

    typedata = tbl_type.objects.all()
    warranties = tbl_addwaranty.objects.filter(user=request.session['uid'])

    today = date.today()

    for w in warranties:

        days_remaining = (w.addwanranty_todate - today).days

        if days_remaining < 0:
            w.warranty_status = "Expired"

        elif days_remaining <= 30:
            w.warranty_status = "Expiring Soon"

        else:
            w.warranty_status = "Active"

        w.save()

        # attach extra variable for template
        w.days_remaining = days_remaining

    return render(
        request,
        'User/MyWarranty.html',
        {
            'typedata': typedata,
            'addwanranty': warranties
        }
    )

def MyRecipt(request):
        typedata=tbl_type.objects.all()
        data=tbl_recipts.objects.filter(user=request.session['uid'])
        return render(request,'User/MyRecipt.html',{'typedata':typedata,'data':data})

def ajaxmywarranty(request):
        tid=request.GET.get('did')
        warrantydata=tbl_addwaranty.objects.filter(typeid=tid)
        return render(request,'User/AjaxMyWarranty.html',{'addwanranty':warrantydata})

def ajaxmyrecipt(request):
        tid=request.GET.get('did')
        data=tbl_recipts.objects.filter(typeid=tid)
        return render(request,'User/AjaxMyRecipt.html',{'data':data})

def Complaint(request):
        viewcomplaint=tbl_complaint.objects.all()
        if request.method=='POST':
                title=request.POST.get('txt_title')
                content=request.POST.get('txt_content')
                tbl_complaint.objects.create(user=tbl_user.objects.get(id=request.session['uid']),
                                             complaint_title=title,
                                             complaint_content=content)
                return render(request,'User/Complaint.html',{'msg':"Complaint Added"})
        else:
                return render(request,'User/Complaint.html',{'viewcomplaint':viewcomplaint})

def FeedBack(request):
        # viewfeedback=tbl_feedback.objects.all()
        if request.method=='POST':
                title=request.POST.get('txt_content')
                tbl_feedback.objects.create(user=tbl_user.objects.get(id=request.session['uid']),feedback_content= title)
                return render(request,'User/FeedBack.html',{'msg':"FeedBack Added"})
        else:
                return render(request,'User/FeedBack.html')

def AddRecipt(request):
         typedata=tbl_type.objects.all()
         if request.method=='POST':
                Description=request.POST.get('txt_description')
                GetDate=request.POST.get('txt_getdate')
                File=request.FILES.get('txt_file')
                Type=tbl_type.objects.get(id=request.POST.get('sel_type'))
                tbl_recipts.objects.create(
                recipts_description=Description,
                recipts_getdate=GetDate,
                recipts_file=File,
                typeid=Type,
                user=tbl_user.objects.get(id=request.session['uid']))
                return render(request,'User/AddRecipt.html',{'msg':"Data Inserted"})
         else:
                return render(request,'User/AddRecipt.html',{'typedata':typedata})


def Logout(request):
        del request.session['uid']
        return redirect('Guest:Login')

def warrantydelete(request,did):
    tbl_addwaranty.objects.get(id=did).delete()
    return redirect('User:Viewwarranty')


from django.db.models import Sum
from decimal import Decimal

def payment(request,bid):

    if 'uid' not in request.session:
        return redirect('Guest:Login')

    booking = tbl_addwaranty.objects.get(id=bid)

    if booking.booking_status == 4:
        return render(request,"User/Payment.html",{
            "msg":"Payment already completed"
        })
    if request.method == "POST":

        booking.booking_amount = total_amount
        booking.total_amount = total_amount
        booking.booking_status = 4
        booking.save()

        return redirect("User:loader")

    return render(request,"User/Payment.html",{
        "booking":booking,
        "total_amount":total_amount
    })

def loader(request):
    if 'uid' not in request.session:
        return redirect('Guest:Login')
    return render(request,"User/Loader.html")

def paymentsuc(request):
    if 'uid' not in request.session:
        return redirect('Guest:Login')
    return render(request,"User/Paymentsuc.html")

from datetime import timedelta
from django.shortcuts import get_object_or_404, redirect

def ExtendWarranty(request,eid):

    warranty = get_object_or_404(tbl_addwaranty,id=eid)

    if request.method == "POST":

        warranty.addwanranty_todate = request.POST.get("todate")
        warranty.warranty_status = "Active"
        warranty.save()

        return redirect('User:Viewwarranty')

    return render(request,"User/ExtendWarranty.html",{'data':warranty})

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







