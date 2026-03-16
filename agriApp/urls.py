
from django.contrib import admin
from django.urls import path
from agriApp import views
from django.contrib.auth import views as auth_views
from django.views.generic.base import RedirectView

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # path('', views.farm_index, name="farm-page"),
    # path('', views.farmers_account,name='account'),
    path('vegetables/',views.post_vegetable, name="vegetables"),
    path('display_vegetables/',views.display_vegetables,name='display_vegetables'),
    path('display_organic/',views.display_organic_vegetables, name='display_organic_vegetables'),
    path('',views.farmer_dashboard, name='dashboard'),
    path('post_horticulture/',views.post_horticulture, name="post_horticulture"),
    path('post_nursery/',views.post_nursery, name="post_nursery"),
    path('post_fertilizer/',views.post_fertilizer, name="post_fertilizer"),
    path('display_fertilizer/',views.display_fertilizer, name='display_fertilizer'),
    path('display_nursery/',views.display_nursery, name='display_nursery'),
    path('post_animal/',views.post_animal, name='post_animal'),
    path('display_animal/',views.display_animal, name='display_animal'),
    path('crops/',views.crops, name='crops'),
    path('post_demands/',views.post_demands, name='post_demands'),
    path('display_demands/',views.display_demands, name='display_demands'),

    path('api/crops/<str:category_name>/', views.CropByCategoryAPI.as_view(), name='crops_by_category'),
     path('api/veg-horti/list/', views.VegHortiListAPI.as_view()),
    path('api/veg-horti/create/', views.VegHortiCreateAPI.as_view()),

    path('api/animal/list/', views.AnimalListAPI.as_view()),
    path('api/animal/create/', views.AnimalCreateAPI.as_view()),

    path('api/nursery/list/', views.NurseryListAPI.as_view()),
    path('api/nursery/create/', views.NurseryCreateAPI.as_view()),

    path('api/gobbar/list/', views.GobbarListAPI.as_view()),
    path('api/gobbar/create/', views.GobbarCreateAPI.as_view()),



    path('demo/',views.demo,name='demo')


]