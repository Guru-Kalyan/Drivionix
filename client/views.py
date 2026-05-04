import json
from django.http import JsonResponse
from django.views import View
from django.db import transaction, IntegrityError
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from common.views import AuthorizedAPIView as auth_view
from .models import Client


# READ
class ReadClientAPIView(auth_view):
    def get(self, request, *args, **kwargs):
        try:
            client_id = request.GET.get('client_id')

            if client_id:
                client = Client.objects.filter(id=client_id).first()
                if not client:
                    return JsonResponse({"status": "failed", "message": "Client not found"}, status=400)

                return JsonResponse({
                    "status": "success",
                    "data": self.__serialize(client)
                }, status=200)

            data = [self.__serialize(obj) for obj in Client.objects.all()]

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
            "client_name": obj.client_name,
            "logo_url": obj.logo_url,
            "is_active": obj.is_active,
            "created_at": obj.created_at,
            "updated_at": obj.updated_at
        }


# CREATE
@method_decorator(csrf_exempt, name='dispatch')
class CreateClientAPIView(View):
    def post(self, request, *args, **kwargs):
        try:
            with transaction.atomic():
                data = json.loads(request.body)

                client_name = data.get('client_name')
                logo_url = data.get('logo_url')
                is_active = data.get('is_active', True)

                if not client_name:
                    return JsonResponse({
                        "status": "failed",
                        "message": "Client name is required"
                    }, status=400)

                client = Client.objects.create(
                    client_name=client_name,
                    logo_url=logo_url,
                    is_active=is_active
                )

                return JsonResponse({
                    "status": "success",
                    "message": "Client created successfully",
                    "id": client.id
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
class UpdateClientAPIView(auth_view):
    def put(self, request, client_id, *args, **kwargs):
        try:
            with transaction.atomic():
                client = Client.objects.filter(id=client_id).first()

                if not client:
                    return JsonResponse({
                        "status": "failed",
                        "message": "Client not found"
                    }, status=400)

                data = json.loads(request.body)

                client.client_name = data.get('client_name', client.client_name)
                client.logo_url = data.get('logo_url', client.logo_url)
                client.is_active = data.get('is_active', client.is_active)

                client.save()

                return JsonResponse({
                    "status": "success",
                    "message": "Client updated successfully"
                }, status=200)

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


# DELETE
class DeleteClientAPIView(auth_view):
    def delete(self, request, client_id, *args, **kwargs):
        try:
            client = Client.objects.filter(id=client_id).first()

            if not client:
                return JsonResponse({
                    "status": "failed",
                    "message": "Client not found"
                }, status=400)

            client.delete()

            return JsonResponse({
                "status": "success",
                "message": "Client deleted successfully"
            }, status=200)

        except Exception as e:
            return JsonResponse({
                "status": "failed",
                "message": str(e)
            }, status=400)