from django.shortcuts import render,redirect
from Admin.models import *
from Guest.models import *
# Create your views here.
def UserReg(request):
    disdata=tbl_district.objects.all()
    if request.method=='POST':
        Name=request.POST.get('txt_name')
        Email=request.POST.get('txt_email')
        Contact=request.POST.get('txt_contact')
        Address=request.POST.get('txt_address')
        Password=request.POST.get('txt_password')
        Photo=request.FILES.get('txt_photo')
        place=tbl_place.objects.get(id=request.POST.get('sel_place'))
        tbl_user.objects.create(place_id=place,user_name=Name,user_email=Email,user_contact=Contact,user_address=Address,user_password=Password,user_photo=Photo,)
        return render(request,'Guest/UserReg.html',{'msg':"Data Inserted"})
    else:
        return render(request,'Guest/UserReg.html',{'dis':disdata})

def ajaxplace(request):
    disd=tbl_district.objects.get(id=request.GET.get('did'))
    placedata=tbl_place.objects.filter(district=disd)
    return render(request,'Guest/Ajaxplace.html',{'data':placedata})

def login(request):
    if request.method=='POST':
        Email=request.POST.get('txt_email')
        Password=request.POST.get('txt_password')
        admincount=tbl_adminReg.objects.filter(AdminReg_Email=Email,AdminReg_Password=Password).count()
        usercount=tbl_user.objects.filter(user_email=Email,user_password=Password).count()
        sellercount=tbl_seller.objects.filter(seller_email=Email,seller_password=Password).count()

        if admincount>0:
            admin=tbl_adminReg.objects.get(AdminReg_Email=Email,AdminReg_Password=Password)
            request.session['aid']=admin.id
            return redirect("Admin:Homepage")
        elif usercount>0:
             user=tbl_user.objects.get(user_email=Email,user_password=Password)
             request.session['uid']=user.id
             return redirect("User:Homepage")
        elif sellercount>0:
            seller=tbl_seller.objects.get(seller_email=Email,seller_password=Password)
            request.session['sid']=seller.id
            return redirect("Seller:Homepage")

        else:
            return render(request,'Guest/Login.html')
    else:
        return render(request,'Guest/Login.html')

def SellerReg(request):
    disdata=tbl_district.objects.all()
    if request.method=='POST':
        Name=request.POST.get('txt_name')
        Email=request.POST.get('txt_email')
        Contact=request.POST.get('txt_contact')
        Address=request.POST.get('txt_address')
        logo=request.FILES.get('txt_logo')
        proof=request.FILES.get('txt_proof')
        place=tbl_place.objects.get(id=request.POST.get('sel_place'))
        password=request.POST.get('txt_password')
        tbl_seller.objects.create(seller_name=Name,seller_email=Email,seller_contact=Contact,seller_address=Address,seller_logo=logo,seller_proof=proof,place_id=place,seller_password=password)
        return render(request,'Guest/SellerReg.html',{'msg':"Data Inserted"})
    else:
        return render(request,'Guest/SellerReg.html',{'dis':disdata})

def Index(request):
    return render(request,"Guest/index.html")
