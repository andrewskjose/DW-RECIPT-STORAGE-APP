from django.urls import path
from Admin import views

app_name="Admin"

urlpatterns = [
    path('District/',views.District,name="District"),
    path('deletedistrict/<int:did>/',views.deletedistrict,name="deletedistrict"),
    path('editdistrict/<int:eid>/',views.editdistrict,name="editdistrict"),

    path('Category/',views.Category,name="Category"),
    path('deletecategory/<int:did>/',views.deletecategory,name="deletecategory"),
    path('editcategory/<int:eid>/',views.editcategory,name="editcategory"),

    path('AdminReg/',views.AdminReg,name="AdminReg"),
    path('deleteadminreg/<int:did>/',views.deleteadminreg,name="deleteadminreg"),
    path('editadminreg/<int:eid>/',views.editadminreg,name="editadminreg"),

    path('Place/',views.Place,name="Place"),
    path('deleteplace/<int:did>/',views.deleteplace,name="deleteplace"),
    path('editplace/<int:eid>/',views.editplace,name="editplace"),

    path('Subcategory/',views.Subcategory,name="Subcategory"),
    path('deletesubcategory/<int:did>/',views.deletesubcategory,name="deletesubcategory"),
    path('editsubcategory/<int:eid>/',views.editsubcategory,name="editsubcategory"),

    path('UserList/',views.UserList,name="UserList"),
    path('acceptuser/<int:id>/',views.acceptuser,name="acceptuser"),
    path('rejectuser/<int:id>',views.rejectuser,name="rejectuser"),
    path('Homepage/',views.Homepage,name="Homepage"),

    path('SellerList/',views.SellerList,name="SellerList"),
    path('accepseller/<int:id>/',views.acceptseller,name="acceptseller"),
    path('rejectseller/<int:id>',views.rejectseller,name="rejectseller"),
    path('Homepage/',views.Homepage,name="Homepage"),

    path('Type/',views.Type,name='Type'),
    path('deletetype/<int:id>/',views.deletetype,name="deletetype"),
    path('edittype/<int:id>/',views.edittype,name="edittype"),

    path('ViewComplaint/',views.viewcomplaint,name='ViewComplaint'),
    path('Reply/<int:cid>/',views.Reply,name="Reply"),

    path('ViewFeedBack/',views.viewfeedback,name='ViewFeedBack'),
  

]   