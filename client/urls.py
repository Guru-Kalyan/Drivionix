from django.urls import path
from . import views

urlpatterns = [
    path('read_client/', views.ReadClientAPIView.as_view(), name='read-client'),
    path('create_client/', views.CreateClientAPIView.as_view(), name='create-client'),
    path('update_client/<int:client_id>/', views.UpdateClientAPIView.as_view(), name='update-client'),
    path('delete_client/<int:client_id>/', views.DeleteClientAPIView.as_view(), name='delete-client'),
]