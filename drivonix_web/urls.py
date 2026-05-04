from django.contrib import admin
from django.urls import path
from django.conf.urls import include
from django.conf import settings
from django.conf.urls.static import static
from django.http import HttpResponse
from django.views.generic import TemplateView
from common.views import DashboardStatsAPIView, custom_404_view

handler404 = custom_404_view

def index(request):
    return HttpResponse("<div><h1>Drivonix Web Backend !!</h1></div>")

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name='index'),

    # Template Routes
    path('login/', TemplateView.as_view(template_name='login.html'), name='login'),
    path('logout/', TemplateView.as_view(template_name='login.html'), name='logout'),
    path('register/', TemplateView.as_view(template_name='register.html'), name='register'),
    path('dashboard/', TemplateView.as_view(template_name='dashboard.html'), name='dashboard'),
    path('cases-page/', TemplateView.as_view(template_name='cases.html'), name='cases'),
    path('categories-page/', TemplateView.as_view(template_name='categories.html'), name='categories'),
    path('clients-page/', TemplateView.as_view(template_name='clients.html'), name='clients'),
    path('hero-page/', TemplateView.as_view(template_name='hero.html'), name='hero'),
    path('products-page/', TemplateView.as_view(template_name='products.html'), name='products'),
    path('404/', custom_404_view, name='404'),
    path('services-page/', TemplateView.as_view(template_name='services.html'), name='services'),

    # API Endpoints
    path('api/dashboard/stats/', DashboardStatsAPIView.as_view(), name='dashboard-stats'),
    path('users/', include('users.urls')),
    path('clients/', include('client.urls')),
    path('case_study/', include('case_study.urls')),
    path('hero/', include('hero.urls')),
    path('category/', include('category.urls')),
    path('product/', include('product.urls')), 
    path('service/', include('service.urls')),
    path('contacts/', include('contact.urls')),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
