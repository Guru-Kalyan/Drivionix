import json
from django.http import JsonResponse
from django.views import View
from django.db import transaction, IntegrityError
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from common.views import AuthorizedAPIView as auth_view
from service.models import Service
from .models import Contact

# READ
class ReadContactAPIView(auth_view):
    def get(self, request, *args, **kwargs):
        try:
            contact_id = request.GET.get('contact_id')
            if contact_id:
                contact = Contact.objects.filter(id=contact_id).first()
                if not contact:
                    return JsonResponse({"status": "failed", "message": "Contact not found"}, status=400)
                
                return JsonResponse({"status": "success", "data": self.__serialize(contact)}, status=200)
            data = [self.__serialize(contact) for contact in Contact.objects.all()]
            return JsonResponse({"status": "success", "data": data}, status=200)
        except Exception as e:
            return JsonResponse({"status": "failed", "message": str(e)}, status=400)
    
    def __serialize(self, obj):
        return {
            "contact_id": obj.id,
            "full_name": obj.full_name,
            "email": obj.email,
            "phone": obj.phone,
            "company": obj.company,
            "service": obj.service.service_name if obj.service else None,
            "project_details": obj.project_details
        }

# CREATE
@method_decorator(csrf_exempt, name='dispatch')
class CreateContactAPIView(View):
    def post(self, request, *args, **kwargs):
        try:
            with transaction.atomic():
                data = json.loads(request.body)

                full_name = data.get('full_name')
                email = data.get('email')
                phone = data.get('phone')
                company = data.get('company')
                service = data.get('service')
                project_details = data.get('project_details')
                if service:
                    service = Service.objects.filter(id=service).first()
                    if not service:
                        return JsonResponse({"status": "failed", "message": "Service not found"}, status=400)

                if not full_name or not email:
                    return JsonResponse({"status": "failed", "message": "Required fields are missing."}, status=400)
                

                contact = Contact.objects.create(
                    full_name=full_name,
                    email=email,
                    phone=phone,
                    company=company,
                    service=service,
                    project_details=project_details
                )
                return JsonResponse({"status": "success", "message": "Contact created successfully", "id": contact.id}, status=201)
        except IntegrityError as e:
            return JsonResponse({"status": "failed", "message": "Database integrity error: " + str(e)}, status=400)
        except Exception as e:
            return JsonResponse({"status": "failed", "message": str(e)}, status=400)

class UpdateContactAPIView(auth_view):
    def put(self, request, contact_id, *args, **kwargs):
        try:
            with transaction.atomic():
                contact = Contact.objects.filter(id=contact_id).first()
                if not contact:
                    return JsonResponse({"status": "failed", "message": "Contact not found"}, status=400)

                data = json.loads(request.body)

                contact.full_name = data.get('full_name', contact.full_name)
                contact.email = data.get('email', contact.email)
                contact.phone = data.get('phone', contact.phone)
                contact.company = data.get('company', contact.company)
                
                service_id = data.get('service_id')
                if service_id:
                    service = Service.objects.filter(id=service_id).first()
                    if not service:
                        return JsonResponse({"status": "failed", "message": "Service not found"}, status=400)
                    contact.service = service

                contact.project_details = data.get('project_details', contact.project_details)
                contact.save()

                return JsonResponse({"status": "success", "message": "Contact updated successfully"}, status=200)
        except IntegrityError as e:
            return JsonResponse({"status": "failed", "message": "Database integrity error: " + str(e)}, status=400)
        except Exception as e:
            return JsonResponse({"status": "failed", "message": str(e)}, status=400)

class DeleteContactAPIView(auth_view):
    def delete(self, request, contact_id, *args, **kwargs):
        try:
            contact = Contact.objects.filter(id=contact_id).first()
            if not contact:
                return JsonResponse({"status": "failed", "message": "Contact not found"}, status=400)
            contact.delete()
            return JsonResponse({"status": "success", "message": "Contact deleted successfully"}, status=200)
        except Exception as e:
            return JsonResponse({"status": "failed", "message": str(e)}, status=400)
