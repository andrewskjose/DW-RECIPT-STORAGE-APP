from django.shortcuts import render,redirect
from Admin.models import *
from Guest.models import *
from User.models import *
# Create your views here.
def District(request):
    districtdata=tbl_district.objects.all()
    if request.method=='POST':
        name=request.POST.get('txt_district')
        tbl_district.objects.create(district_name=name)
        return render(request,'Admin/District.html',{'msg':"Data Inserted"})
    else:   
        return render(request,'Admin/District.html',{'disdata':districtdata})

def deletedistrict(request,did):
    tbl_district.objects.get(id=did).delete()
    return redirect('Admin:District')

def editdistrict(request,eid):
    editdata=tbl_district.objects.get(id=eid)
    if request.method=='POST':
        name=request.POST.get('txt_district')
        editdata.district_name=name
        editdata.save()
        return render(request,'Admin/District.html',{'msg':"Data Updated"})
    else:
        return render(request,'Admin/District.html',{'editdata':editdata})


def Category(request):
    categorydata=tbl_category.objects.all()
    if request.method=='POST':
        name=request.POST.get('txt_category')
        tbl_category.objects.create(category_name=name)
        return render(request,'Admin/Category.html',{'msg':"Data Inserted"})
    else:
        return render(request,'Admin/Category.html',{'catdata':categorydata})

def deletecategory(request,did):
    tbl_category.objects.get(id=did).delete()
    return redirect('Admin:Category')

def editcategory(request,eid):
    editdata=tbl_category.objects.get(id=eid)
    if request.method=='POST':
        name=request.POST.get('txt_category')
        editdata.category_name=name
        editdata.save()
        return render(request,'Admin/Category.html',{'msg':"Data Updated"})
    else:
        return render(request,'Admin/Category.html',{'editdata':editdata})

def AdminReg(request):
    admindata=tbl_adminReg.objects.all()
    if request.method=='POST':
        Name=request.POST.get('txt_Name')
        Email=request.POST.get('txt_Email')
        Password=request.POST.get('txt_Password')
        tbl_adminReg.objects.create(AdminReg_Name=Name,AdminReg_Email=Email,AdminReg_Password=Password)
        return render(request,'Admin/AdminReg.html',{'msg':"Data Inserted"})
    else:
        return render(request,'Admin/AdminReg.html',{'admindata':admindata})

def deleteadminreg(request,did):
    tbl_adminreg.objects.get(id=did).delete()
    return redirect('Admin:AdminReg')

def editadminreg(request,eid):
    editdata=tbl_AdminReg.objects.get(id=eid)
    if request.method=='POST':
        name=request.POST.get('txt_Name')
        Email=request.POST.get('txt_Email')
        Password=request.POST.get('txt_Password')
        editdata.AdminReg_Name=name
        editdata.AdminReg_Email=Email
        editdata.AdminReg_Password=Password
        editdata.save()
        return render(request,'Admin/AdminReg.html',{'msg':"Data Updated"})
    else:
        return render(request,'Admin/AdminReg.html',{'editdata':editdata})

def Place(request):
    districtdata=tbl_district.objects.all()
    placedata=tbl_place.objects.all()
    if request.method=='POST':
        pname=request.POST.get('txt_place')
        districtid=tbl_district.objects.get(id=request.POST.get('sel_district'))
        tbl_place.objects.create(place_name=pname,district=districtid)
        return render(request,'Admin/Place.html',{'msg':"Data Inserted"})
    else:
        return render(request,'Admin/Place.html',{'dis':districtdata,'plc':placedata})
                                                        
                                                                                
def deleteplace(request,did):
    tbl_place.objects.get(id=did).delete()
    return redirect('Admin:Place')

def editplace(request,eid):
    editdata=tbl_place.objects.get(id=eid)
    if request.method=='POST':
        name=request.POST.get('txt_place')
        editdata.place_name=name
        editdata.save()
        return render(request,'Admin/Place.html',{'msg':"Data Updated"})
    else:
        return render(request,'Admin/Place.html',{'editdata':editdata})

def Subcategory(request):
    categorydata=tbl_category.objects.all()
    catdata=tbl_category.objects.all()
    subdata=tbl_subcategory.objects.all()
    if request.method=='POST':
        subcatname=request.POST.get('txt_subcategory')
        categoryid=tbl_category.objects.get(id=request.POST.get('sel_category'))
        tbl_subcategory.objects.create(subcategory_name=subcatname,category=categoryid)
        return render(request,'Admin/Subcategory.html',{'msg':"Data Inserted"})
    else:
        return render(request,'Admin/Subcategory.html',{'cat':catdata,'sub':subdata})

def deletesubcategory(request,did):
    tbl_subcategory.objects.get(id=did).delete()
    return redirect('Admin:Subcategory')

def editsubcategory(request,eid):
    editdata=tbl_subcategory.objects.get(id=eid)
    if request.method=='POST':
        name=request.POST.get('txt_subcategory')
        editdata.subcategory_name=name
        editdata.save()
        return render(request,'Admin/Subcategory.html',{'msg':"Data Updated"})
    else:
        return render(request,'Admin/Subcategory.html',{'editdata':editdata})

def UserList(request):
    userlistdata=tbl_user.objects.filter(user_status=0)
    return render(request,'Admin/UserList.html',{'userlistdata':userlistdata})

def acceptuser(request,id):
    data=tbl_user.objects.get(id=id)
    data.user_status=1
    data.save()
    return render(request,'Admin/UserList.html',{'msg':"Verified"})

def rejectuser(request,id):
    data=tbl_user.objects.get(id=id)
    data.user_status=2
    data.save()
    return render(request,'Admin/UserList.html',{'msg':"Rejected"})

def Homepage(request):
    return render(request,"Admin/Homepage.html")

def SellerList(request):
    sellerlistdata=tbl_seller.objects.filter(seller_status=0)
    return render(request,'Admin/SellerList.html',{'sellerlistdata':sellerlistdata})

def acceptseller(request,id):
    data=tbl_seller.objects.get(id=id)
    data.seller_status=1
    data.save()
    return render(request,'Admin/SellerList.html',{'msg':"Verified"})

def rejectseller(request,id):
    data=tbl_seller.objects.get(id=id)
    data.seller_status=2
    data.save()
    return render(request,'Admin/SellerList.html',{'msg':"Rejected"})

def Type(request):
    typedata=tbl_type.objects.all()
    if request.method=='POST':
        typename=request.POST.get('txt_type')
        tbl_type.objects.create(type_name=typename)
        return render(request,'Admin/Type.html',{'msg':"Data Added"})
    else:
        return render(request,'Admin/Type.html',{'typedata':typedata})

def deletetype(request,id):
    tbl_type.objects.get(id=id).delete()
    return redirect('Admin:Type')

def edittype(request,id):
    editdata=tbl_type.objects.get(id=id)
    typedata=tbl_type.objects.all()
    if request.method=='POST':
        typename=request.POST.get('txt_type')
        editdata.type_name=typename 
        editdata.save()
        return render(request,'Admin/Type.html',{'msg':"Data Updated"})
    else:
        return render(request,'Admin/Type.html',{'editdata':editdata,'typedata':typedata})



def viewcomplaint(request):
    viewcomplaint=tbl_complaint.objects.all()
    return render(request,'Admin/ViewComplaint.html',{'complaintdata':viewcomplaint})

def Reply(request,cid):
    cdata=tbl_complaint.objects.get(id=cid)
    if request.method=='POST':
        reply=request.POST.get('txt_reply')
        cdata.complaint_replay=reply
        cdata.complaint_status=1
        cdata.save()
        return render(request,'Admin/Reply.html',{'msg':"Replied"})
    else:
        return render(request,'Admin/Reply.html')

def viewfeedback(request):
    viewselfeedback=tbl_feedback.objects.filter(seller__isnull=False)
    viewuserfeedback=tbl_feedback.objects.filter(user__isnull=False)
    return render(request,'Admin/ViewFeedBack.html',{'viewselfeedback':viewselfeedback,'viewuserfeedback':viewuserfeedback})

