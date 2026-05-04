from django.urls import path
from . import views
urlpatterns = [
    path('register/', views.RegisterView.as_view(), name='index'),
    path('auth/', views.LoginView.as_view(), name='login'),
    path('me/', views.AuthAPIView.as_view(), name='auth'),
]