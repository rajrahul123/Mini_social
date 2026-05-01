from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('login/', views.user_login, name='login'),
    path('register/', views.register, name='register'),
    path('logout/', views.user_logout, name='logout'),

    path('create/', views.create_post, name='create_post'),
    path('like/<int:id>/', views.like_post, name='like_post'),
    path('comment/<int:id>/', views.comment_post, name='comment_post'),

    path('profile/<int:id>/', views.profile, name='profile'),
    path('edit-profile/', views.edit_profile, name='edit_profile'),
    path('follow/<int:id>/', views.follow_user, name='follow'),

    path('chat/<int:user_id>/', views.chat, name='chat'),
    path('suggestions/', views.suggestions, name='suggestions'),
    path('notifications/', views.notifications, name='notifications'),
  
]