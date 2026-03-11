from django.urls import path
from Seller import views

app_name="Seller"

urlpatterns = [

    path('Homepage/',views.Homepage,name="Homepage"),
    path('MyProfile/',views.MyProfile,name="MyProfile"),
    path('EditProfile/',views.EditProfile,name="EditProfile"),
    path('ChangePassword/',views.ChangePassword,name="ChangePassword"),
    path('AddProduct/',views.AddProduct,name="AddProduct"),
    path('deleteproduct/<int:did>/',views.deleteproduct,name="deleteproduct"),
    path('editproduct/<int:eid>/',views.editproduct,name="editproduct"),
    path('manage/<int:pid>/',views.manage,name="Manage"),
    path('AddFeedback/',views.FeedBack,name="AddFeedBack"),
    path('delete/<int:id>/<int:pid>/',views.delete,name="delete"),


    
]