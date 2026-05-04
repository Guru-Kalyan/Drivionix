from django.urls import path
from . import views

urlpatterns = [
    path('read_contacts/', views.ReadContactAPIView.as_view(), name='read_contacts'),
    path('create_contacts/', views.CreateContactAPIView.as_view(), name='create_contact'),
    path('update_contacts/<int:contact_id>/', views.UpdateContactAPIView.as_view(), name='update_contact'),
    path('delete_contacts/<int:contact_id>/', views.DeleteContactAPIView.as_view(), name='delete_contact'),
]