from django.contrib import admin
from django.urls import path
from namma_app import views
from django.contrib.auth import views as auth_views
from django.views.generic.base import RedirectView

from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('districts/', views.load_district, name='districts'),
    path('taluku/', views.load_taluku, name='taluku'),
    path('villages/', views.load_villages, name='villages'),

    path('',views.registration,name='registration'),
    path("android_register/", views.AndroidRegisterAPI.as_view(), name="android_register"),
    path('fb_post/',views.fb_post,name='fb_post'),
    path('fb/',views.fb,name='fb')


]