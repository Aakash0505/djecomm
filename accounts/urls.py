from django.urls import path
from .views import *
urlpatterns = [
    path('registration/', register, name='register'),
    path('login/', login_page, name='login'),     
    path('logout/', logout_page, name='logout'),  
]
