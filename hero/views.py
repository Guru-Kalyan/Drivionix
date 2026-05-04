import json
from django.http import JsonResponse
from django.views import View
from django.db import transaction, IntegrityError
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from common.views import AuthorizedAPIView as auth_view
from .models import HeroSection


# READ
class ReadHeroSectionAPIView(auth_view):
    def get(self, request, *args, **kwargs):
        try:
            hero_id = request.GET.get('hero_id')

            if hero_id:
                hero = HeroSection.objects.filter(id=hero_id).first()
                if not hero:
                    return JsonResponse({
                        "status": "failed",
                        "message": "Hero section not found"
                    }, status=400)

                return JsonResponse({
                    "status": "success",
                    "data": self.__serialize(hero)
                }, status=200)

            data = [self.__serialize(obj) for obj in HeroSection.objects.all()]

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
            "badge_text": obj.badge_text,
            "headline_before_accent": obj.headline_before_accent,
            "accent_text": obj.accent_text,
            "headline_after_accent": obj.headline_after_accent,
            "subtitle": obj.subtitle,
            "is_active": obj.is_active,
            "created_at": obj.created_at,
            "updated_at": obj.updated_at
        }


# CREATE
class CreateHeroSectionAPIView(auth_view):
    def post(self, request, *args, **kwargs):
        try:
            with transaction.atomic():
                data = json.loads(request.body)

                headline_before = data.get('headline_before_accent')
                accent_text = data.get('accent_text')

                if not headline_before or not accent_text:
                    return JsonResponse({
                        "status": "failed",
                        "message": "Headline and accent text are required"
                    }, status=400)

                hero = HeroSection.objects.create(
                    badge_text=data.get('badge_text'),
                    headline_before_accent=headline_before,
                    accent_text=accent_text,
                    headline_after_accent=data.get('headline_after_accent'),
                    subtitle=data.get('subtitle'),
                    is_active=data.get('is_active', True)
                )

                return JsonResponse({
                    "status": "success",
                    "message": "Hero section created successfully",
                    "id": hero.id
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
class UpdateHeroSectionAPIView(auth_view):
    def put(self, request, hero_id, *args, **kwargs):
        try:
            with transaction.atomic():
                hero = HeroSection.objects.filter(id=hero_id).first()

                if not hero:
                    return JsonResponse({
                        "status": "failed",
                        "message": "Hero section not found"
                    }, status=400)

                data = json.loads(request.body)

                hero.badge_text = data.get('badge_text', hero.badge_text)
                hero.headline_before_accent = data.get('headline_before_accent', hero.headline_before_accent)
                hero.accent_text = data.get('accent_text', hero.accent_text)
                hero.headline_after_accent = data.get('headline_after_accent', hero.headline_after_accent)
                hero.subtitle = data.get('subtitle', hero.subtitle)
                hero.is_active = data.get('is_active', hero.is_active)

                hero.save()

                return JsonResponse({
                    "status": "success",
                    "message": "Hero section updated successfully"
                }, status=200)

        except Exception as e:
            return JsonResponse({
                "status": "failed",
                "message": str(e)
            }, status=400)


# DELETE
class DeleteHeroSectionAPIView(auth_view):
    def delete(self, request, hero_id, *args, **kwargs):
        try:
            hero = HeroSection.objects.filter(id=hero_id).first()

            if not hero:
                return JsonResponse({
                    "status": "failed",
                    "message": "Hero section not found"
                }, status=400)

            hero.delete()

            return JsonResponse({
                "status": "success",
                "message": "Hero section deleted successfully"
            }, status=200)

        except Exception as e:
            return JsonResponse({
                "status": "failed",
                "message": str(e)
            }, status=400)