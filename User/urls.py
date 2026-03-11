from django.urls import path
from User import views

app_name="User"

urlpatterns = [
    path('Homepage/',views.Homepage,name="Homepage"),
    path('MyProfile/',views.MyProfile,name="MyProfile"),
    path('Editprofile/',views.Editprofile,name="Editprofile"),
    path('ChangePassword/',views.ChangePassword,name="ChangePassword"),
    path('Complaint/',views.Complaint,name="Complaint"),
    path('FeedBack/',views.FeedBack,name="FeedBack"),
    path('ViewProduct/',views.ViewProduct,name="ViewProduct"),
    path('Addwarranty/',views.Addwarranty,name="Addwarranty"),
    path('Viewwarranty/',views.Viewwarranty,name="Viewwarranty"),
    path('ajaxmywarranty/',views.ajaxmywarranty,name="ajaxmywarranty"),
    path('warrantydelete/<int:did>',views.warrantydelete,name="warrantydelete"),
    path('ExtendWarranty/<int:eid>',views.ExtendWarranty,name="ExtendWarranty"),
    path('AddRecipt/',views.AddRecipt,name="AddRecipt"),
    path('MyRecipt/',views.MyRecipt,name="MyRecipt"),
    path('ajaxmyrecipt/',views.ajaxmyrecipt,name="ajaxmyrecipt"),
    path('Logout/',views.Logout,name="Logout"),
    
     path("payment/<int:bid>",views.payment,name="payment"),
    path('loader/',views.loader, name='loader'),
    path('paymentsuc/',views.paymentsuc, name='paymentsuc'),
    path('ExtendWarranty/',views.ExtendWarranty, name='ExtendWarranty'),
    

]
