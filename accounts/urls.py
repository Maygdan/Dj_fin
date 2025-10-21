from django.urls import path, include
from . import views

app_name='account'
urlpatterns = [
    path('login/', views.BaseRegisterView.as_view(), name='login'),
    path('logout/', views.LogoutView.as_view(), name='logout'),]
