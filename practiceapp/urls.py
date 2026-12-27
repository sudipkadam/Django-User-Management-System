
from django.urls import path
from . import views

urlpatterns = [

    path('getadduserpage/', views.GetAddUserPage,
         name='getadduserpage'),

    path('createuser/', views.Createuser,
         name='createuser'),

    path('', views.GetShowallUser,
         name='getshwalluser'),

    path('searchuser/', views.Searchuser,
         name='searchuser'),

    path('getupdateuserpage/', views.GetUpdateUserPage,
         name='getupdateuserpage'),

    path('showuserforupdatepage/', views.showuserforupdatepage,
         name='showuserforupdatepage'),

    path('updateuser/', views.UpdateUser, name='updateuser'),

    path('deleteuser/<str:username>/', views.DeleteUser,
         name='deleteuser'),
    
]
