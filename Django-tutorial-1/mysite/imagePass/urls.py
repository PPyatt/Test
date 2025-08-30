# This file was not added by default, 
# and needs to be added for each app that is added

from django.urls import path
from .views import image_login_view #added for imagePass
from .views import register_view, home
#from . import views
from django.contrib.auth import views as auth_views


urlpatterns = [
    #path("", views.login, name="login"),
    path('', image_login_view, name='login'), # added for image password
    #path("/imagePass", views.imagePass, name='imagePass'),
    path('register/', register_view, name='register'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('home/', home, name='home')
]