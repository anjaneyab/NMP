
from django.contrib import admin
from django.urls import path
from agriApp import views
from django.contrib.auth import views as auth_views
from django.views.generic.base import RedirectView

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # path('', views.farm_index, name="farm-page"),
    path('',views.farmers_account,name='account'),
    path('vegetables/',views.post_vegetable,name="vegetables"),
    path('display_vegetables/',views.display_vegetables,name='disp_vegetables'),

    path('demo/',views.demo,name='demo')


]