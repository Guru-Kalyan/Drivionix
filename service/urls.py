from django.urls import path
from . import views

urlpatterns = [
    path('read_services/', views.ReadServiceAPIView.as_view(), name='read-service'),
    path('create_services/', views.CreateServiceAPIView.as_view(), name='create-service'),
    path('update_services/<str:service_id>/', views.UpdateServiceAPIView.as_view(), name='update-service'),
    path('delete_services/<str:service_id>/', views.DeleteServiceAPIView.as_view(), name='delete-service'),
]
