from django.urls import path
from . import views

urlpatterns = [
    path('read_product/', views.ReadProductAPIView.as_view(), name='read-product'),
    path('create_product/', views.CreateProductAPIView.as_view(), name='create-product'),
    path('update_product/<int:product_id>/', views.UpdateProductAPIView.as_view(), name='update-product'),
    path('delete_product/<int:product_id>/', views.DeleteProductAPIView.as_view(), name='delete-product'),
]