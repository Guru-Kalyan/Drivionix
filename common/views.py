from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from django.views import View
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from common.permissions.auth import Authentication, Authorization
from common.permissions.exceptions import AutheticationFailed, ImposterException, TokenExpired

from hero.models import HeroSection
from category.models import Category
from product.models import Product
from service.models import Service
from client.models import Client
from case_study.models import CaseStudy

def custom_404_view(request, exception=None):
    return render(request, '404.html', status=404)

class CORSAPIView(View):

    @method_decorator(csrf_exempt)
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(request, *args, **kwargs)
    
    def options(self, request, *args, **kwargs):
        res = HttpResponse('', "application/json", status=200)
        res['Access-Control-Allow-Origin'] = '*'
        res["Access-Control-Allow-Headers"] = "*"
        res["Access-Control-Expose-Headers"] = "Authorization, user"
        res["Access-Control-Allow-Credentials"] = "true"
        res["Access-Control-Allow-Methods"] = "GET, POST, PUT, PATCH, DELETE, OPTIONS"
        return res

class AuthorizedAPIView(Authorization, CORSAPIView):
    @method_decorator(csrf_exempt)
    def dispatch(self, request, *args, **kwargs):
        if request.method != "OPTIONS":
            try:
                self.authorize(request)
            except AutheticationFailed as e:
                return JsonResponse({"error": str(e)}, status=401)
            except ImposterException as e:
                return JsonResponse({"error": str(e)}, status=403)
            except TokenExpired as e:
                return JsonResponse({"error": str(e)}, status=401)

        return super().dispatch(request, *args, **kwargs)

class DashboardStatsAPIView(AuthorizedAPIView):
    def get(self, request, *args, **kwargs):
        try:
            stats = {
                "hero_count": HeroSection.objects.count(),
                "category_count": Category.objects.count(),
                "product_count": Product.objects.count(),
                "service_count": Service.objects.count(),
                "client_count": Client.objects.count(),
                "case_study_count": CaseStudy.objects.count(),
            }
            return JsonResponse({"status": "success", "data": stats}, status=200)
        except Exception as e:
            return JsonResponse({"status": "failed", "message": str(e)}, status=400)
