
import json
from django.http import JsonResponse
from django.views import View
from django.db import transaction, IntegrityError
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from common.views import AuthorizedAPIView as auth_view
from service.models import Service
from category.models import Category


# READ
class ReadServiceAPIView(View):
    def get(self, request, *args, **kwargs):
        try:
            service_id = request.GET.get('service_id')

            if service_id:
                service = Service.objects.filter(service_id=service_id).first()
                if not service:
                    return JsonResponse({"status": "failed", "message": "Service not found"}, status=400)

                return JsonResponse({"status": "success", "data": self.__serialize(service)}, status=200)

            data = [self.__serialize(service) for service in Service.objects.all()]
            return JsonResponse({"status": "success", "data": data}, status=200)

        except Exception as e:
            return JsonResponse({"status": "failed", "message": str(e)}, status=400)

    def __serialize(self, obj):
        return {
            "id": obj.id,
            "service_id": obj.service_id,
            "service_name": obj.service_name,
            "category_id": obj.category.id if obj.category else None,
            "category_name": obj.category.category_name if obj.category else None,
            "short_description": obj.short_description,
            "description": obj.description,
            "icon": obj.icon.url if obj.icon else None,
            "image": obj.image.url if obj.image else None,
            "is_active": obj.is_active,
            "created_at": obj.created_at,
            "updated_at": obj.updated_at
        }


# CREATE
@method_decorator(csrf_exempt, name='dispatch')
class CreateServiceAPIView(View):
    def post(self, request, *args, **kwargs):
        try:
            with transaction.atomic():
                data = json.loads(request.body)

                service_id = data.get('service_id')
                service_name = data.get('service_name')
                category_id = data.get('category_id')

                short_description = data.get('short_description')
                description = data.get('description')
                is_active = data.get('is_active', True)

                if not service_id or not service_name or not category_id:
                    return JsonResponse({
                        "status": "failed",
                        "message": "Required fields are missing."
                    }, status=400)

                category = Category.objects.filter(id=category_id).first()
                if not category:
                    return JsonResponse({"status": "failed", "message": "Category not found"}, status=400)

                service = Service.objects.create(
                    service_id=service_id,
                    service_name=service_name,
                    category=category,
                    short_description=short_description,
                    description=description,
                    icon=data.get('icon_url'),
                    image=data.get('image_url'),
                    is_active=is_active
                )

                return JsonResponse({
                    "status": "success",
                    "message": "Service created successfully",
                    "service_id": service.service_id
                }, status=201)

        except IntegrityError as e:
            return JsonResponse({
                "status": "failed",
                "message": "Database integrity error: " + str(e)
            }, status=400)

        except Exception as e:
            return JsonResponse({
                "status": "failed",
                "message": str(e)
            }, status=400)


# UPDATE
class UpdateServiceAPIView(auth_view):
    def put(self, request, service_id, *args, **kwargs):
        try:
            with transaction.atomic():
                service = Service.objects.filter(service_id=service_id).first()
                if not service:
                    return JsonResponse({"status": "failed", "message": "Service not found"}, status=400)

                data = json.loads(request.body)

                service.service_name = data.get('service_name', service.service_name)
                service.short_description = data.get('short_description', service.short_description)
                service.description = data.get('description', service.description)
                
                if 'icon_url' in data:
                    service.icon = data.get('icon_url')
                if 'image_url' in data:
                    service.image = data.get('image_url')
                    
                service.is_active = data.get('is_active', service.is_active)

                category_id = data.get('category_id')
                if category_id:
                    category = Category.objects.filter(id=category_id).first()
                    if not category:
                        return JsonResponse({"status": "failed", "message": "Category not found"}, status=400)
                    service.category = category

                service.save()

                return JsonResponse({
                    "status": "success",
                    "message": "Service updated successfully"
                }, status=200)

        except IntegrityError as e:
            return JsonResponse({
                "status": "failed",
                "message": "Database integrity error: " + str(e)
            }, status=400)

        except Exception as e:
            return JsonResponse({
                "status": "failed",
                "message": str(e)
            }, status=400)


# DELETE
class DeleteServiceAPIView(auth_view):
    def delete(self, request, service_id, *args, **kwargs):
        try:
            service = Service.objects.filter(service_id=service_id).first()

            if not service:
                return JsonResponse({"status": "failed", "message": "Service not found"}, status=400)

            service.delete()

            return JsonResponse({
                "status": "success",
                "message": "Service deleted successfully"
            }, status=200)

        except Exception as e:
            return JsonResponse({
                "status": "failed",
                "message": str(e)
            }, status=400)