from django.contrib import admin
from django.urls import path, include
from NewsApp import views
from django.contrib.auth import views as auth_views
from django.views.generic.base import RedirectView

from django.conf import settings
from django.conf.urls.static import static

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
context = views.context_data()
urlpatterns = [
    path('', views.home, name="home-page"),
    path('login',auth_views.LoginView.as_view(template_name="login.html",redirect_authenticated_user = True,extra_context = context),name='login-page'),
    path('logout',views.logoutuser,name='logout'),
    path('userlogin', views.login_user, name="login-user"),
    path('profile', views.profile, name="profile-page"),
    path('update_profile', views.update_profile, name="update-profile"),
    path('update_password', views.update_password, name="update-password"),
    path('new_post', views.manage_post, name="new-post"),
    path('new_stall',views.stall_post, name='stall_post'),#new stall registration
    path('krushimela/', views.krushimela, name="krushimela"),# view krushimela category post
    path('krushimela/<int:pk>', views.view_post, name="view-krushimela"), # single page view
    path('edit_post/<int:pk>', views.manage_post, name="edit-post"),
    path('save_post', views.save_post, name="save-post"),
    path('post/<int:pk>', views.view_post, name="view-post"),
    path('save_comment', views.save_comment, name="save-comment"),
    path('posts', views.list_posts, name="all-posts"),
    path('category/<int:pk>', views.category_posts, name="category-post"),
    path('delete_post/<int:pk>', views.delete_post, name="delete-post"),
    path('delete_comment/<int:pk>', views.delete_comment, name="delete-comment"),
    path('registration/',views.registration, name='registration'),
    path('post_apmc_rates/',views.post_apmc_rates, name='post_apmc_rates'),
    path('fb_post/',views.auto_fb_post, name='fb_post'),
    path('video/',views.video, name='video'),

    path('text_to_speech', views.text_to_speech, name='text_to_speech'),
    path('audio/', views.list_audio, name='list_audio'),
    path('download/<str:filename>/', views.download_audio, name='download_audio'),
    path('delete/<str:filename>/', views.delete_audio, name='delete_audio'),
    path('contact', views.contact, name='contact'),
    path('privacy', views.privacy, name='privacy'),
    path('about', views.about, name='about'),

    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/home/', views.home_api, name='home_api'),
    path('api/post/<int:pk>/', views.view_post_api, name='view_post_api'),
    path('api/save-token/', views.save_fcm_token),
    path('api/notify-all/', views.notify_all_users),
]+ static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)