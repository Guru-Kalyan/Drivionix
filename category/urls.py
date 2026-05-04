from django.urls import path
from . import views
urlpatterns = [
    path('read_category/', views.ReadCategoryAPIView.as_view(), name='read-category'),
    path('create_category/', views.CreateCategoryAPIView.as_view(), name='create-category'),
    path('update_category/<str:category_id>/', views.UpdateCategoryAPIView.as_view(), name='update-category'),
    path('delete_category/<str:category_id>/', views.DeleteCategoryAPIView.as_view(), name='delete-category'),
]