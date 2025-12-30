from django.urls import path

import users.views as views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path("profile/", views.user_ui, name='profile'),
]