from django.urls import path
from Guest import views

app_name="Guest"

urlpatterns = [
    path('UserReg/',views.UserReg,name="UserReg"),
    path('Login/',views.login,name="Login"),
    path('ajaxplace/',views.ajaxplace,name="ajaxplace"),
    path('SellerReg/',views.SellerReg,name="SellerReg"),
    path('index/',views.Index,name="Index")
]
