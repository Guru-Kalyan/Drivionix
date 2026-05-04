import json
from django.http import JsonResponse
from django.views import View
from django.db import transaction, IntegrityError
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from common.views import AuthorizedAPIView as auth_view
from .models import Category


# READ
class ReadCategoryAPIView(auth_view):
    def get(self, request, *args, **kwargs):
        try:
            category_id = request.GET.get('category_id')

            if category_id:
                category = Category.objects.filter(category_id=category_id).first()
                if not category:
                    return JsonResponse({
                        "status": "failed",
                        "message": "Category not found"
                    }, status=400)

                return JsonResponse({
                    "status": "success",
                    "data": self.__serialize(category)
                }, status=200)

            data = [self.__serialize(obj) for obj in Category.objects.all()]

            return JsonResponse({
                "status": "success",
                "data": data
            }, status=200)

        except Exception as e:
            return JsonResponse({
                "status": "failed",
                "message": str(e)
            }, status=400)

    def __serialize(self, obj):
        return {
            "id": obj.id,
            "category_id": obj.category_id,
            "category_name": obj.category_name,
            "tagline": obj.tagline,
            "description": obj.description,
            "card_image": obj.card_image.url if obj.card_image else None,
            "hero_image": obj.hero_image.url if obj.hero_image else None,
            "is_active": obj.is_active,
            "created_at": obj.created_at,
            "updated_at": obj.updated_at
        }


# CREATE (supports image upload)
class CreateCategoryAPIView(auth_view):
    def post(self, request, *args, **kwargs):
        try:
            with transaction.atomic():

                data = json.loads(request.body)

                category_id = data.get('category_id')
                category_name = data.get('category_name')
                tagline = data.get('tagline')
                description = data.get('description')
                card_image_url = data.get('card_image_url')
                hero_image_url = data.get('hero_image_url')
                is_active = data.get('is_active', True)

                if not category_id or not category_name:
                    return JsonResponse({
                        "status": "failed",
                        "message": "category_id and category_name are required"
                    }, status=400)

                category = Category.objects.create(
                    category_id=category_id,
                    category_name=category_name,
                    tagline=tagline,
                    description=description,
                    card_image=card_image_url,
                    hero_image=hero_image_url,
                    is_active=is_active
                )

                return JsonResponse({
                    "status": "success",
                    "message": "Category created successfully",
                    "id": category.id
                }, status=201)

        except IntegrityError as e:
            return JsonResponse({
                "status": "failed",
                "message": str(e)
            }, status=400)

        except Exception as e:
            return JsonResponse({
                "status": "failed",
                "message": str(e)
            }, status=400)


# UPDATE
class UpdateCategoryAPIView(auth_view):
    def put(self, request, category_id, *args, **kwargs):
        try:
            with transaction.atomic():
                category = Category.objects.filter(category_id=category_id).first()

                if not category:
                    return JsonResponse({
                        "status": "failed",
                        "message": "Category not found"
                    }, status=400)

                data = json.loads(request.body)

                category.category_name = data.get('category_name', category.category_name)
                category.tagline = data.get('tagline', category.tagline)
                category.description = data.get('description', category.description)
                category.is_active = data.get('is_active', category.is_active)

                # Image update
                if 'card_image' in data:
                    category.card_image = data.get('card_image')

                if 'hero_image' in data:
                    category.hero_image = data.get('hero_image')

                category.save()

                return JsonResponse({
                    "status": "success",
                    "message": "Category updated successfully"
                }, status=200)

        except Exception as e:
            return JsonResponse({
                "status": "failed",
                "message": str(e)
            }, status=400)


# DELETE
class DeleteCategoryAPIView(auth_view):
    def delete(self, request, category_id, *args, **kwargs):
        try:
            category = Category.objects.filter(category_id=category_id).first()

            if not category:
                return JsonResponse({
                    "status": "failed",
                    "message": "Category not found"
                }, status=400)

            category.delete()

            return JsonResponse({
                "status": "success",
                "message": "Category deleted successfully"
            }, status=200)

        except Exception as e:
            return JsonResponse({
                "status": "failed",
                "message": str(e)
            }, status=400)