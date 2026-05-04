from django.urls import path
from . import views


urlpatterns = [
    path('read_hero/', views.ReadHeroSectionAPIView.as_view(), name='read-hero'),
    path('create_hero/', views.CreateHeroSectionAPIView.as_view(), name='create-hero'),
    path('update_hero/<int:hero_id>/', views.UpdateHeroSectionAPIView.as_view(), name='update-hero'),
    path('delete_hero/<int:hero_id>/', views.DeleteHeroSectionAPIView.as_view(), name='delete-hero'),
]