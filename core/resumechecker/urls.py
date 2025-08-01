from django.urls import path
from . import views

urlpatterns = [
    path('', views.choose_login, name='choose_login'),
    path('postlogin/', views.postlogin, name='postlogin'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('analytics/', views.analytics, name='analytics'),
    path('register/', views.register, name='register'),
    path('analyze/', views.analyze, name='analyze'),
    path('logout/', views.custom_logout, name='logout'),
]