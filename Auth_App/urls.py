from django.urls import path
from Auth_App.views import *


urlpatterns = [
    
    path('', registerpage, name = 'registerpage'),
    path('loginpage/', loginpage, name='loginpage'),
    path('change_pass/', change_pass, name='change_pass'),
    path('logoutpage/', logoutpage, name='logoutpage'),


    path('dashboard/', dashboard, name='dashboard'),
]
