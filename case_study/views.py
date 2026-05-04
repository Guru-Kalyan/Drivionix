import json
from django.http import JsonResponse
from django.views import View
from django.db import transaction, IntegrityError
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from common.views import AuthorizedAPIView as auth_view
from .models import CaseStudy


# READ
class ReadCaseStudyAPIView(auth_view):
    def get(self, request, *args, **kwargs):
        try:
            case_study_id = request.GET.get('case_study_id')

            if case_study_id:
                case = CaseStudy.objects.filter(id=case_study_id).first()
                if not case:
                    return JsonResponse({"status": "failed", "message": "Case study not found"}, status=400)

                return JsonResponse({"status": "success", "data": self.__serialize(case)}, status=200)

            data = [self.__serialize(obj) for obj in CaseStudy.objects.all()]
            return JsonResponse({"status": "success", "data": data}, status=200)

        except Exception as e:
            return JsonResponse({"status": "failed", "message": str(e)}, status=400)

    def __serialize(self, obj):
        return {
            "id": obj.id,
            "title": obj.title,
            "industry": obj.industry,
            "challenge": obj.challenge,
            "solution": obj.solution,
            "result_metrics": obj.result_metrics,
            "is_active": obj.is_active,
            "created_at": obj.created_at,
            "updated_at": obj.updated_at
        }


# CREATE
@method_decorator(csrf_exempt, name='dispatch')
class CreateCaseStudyAPIView(View):
    def post(self, request, *args, **kwargs):
        try:
            with transaction.atomic():
                data = json.loads(request.body)

                title = data.get('title')
                industry = data.get('industry')
                challenge = data.get('challenge')
                solution = data.get('solution')
                result_metrics = data.get('result_metrics')
                is_active = data.get('is_active', True)

                if not title or not industry or not challenge or not solution:
                    return JsonResponse({
                        "status": "failed",
                        "message": "Required fields are missing"
                    }, status=400)

                case = CaseStudy.objects.create(
                    title=title,
                    industry=industry,
                    challenge=challenge,
                    solution=solution,
                    result_metrics=result_metrics,
                    is_active=is_active
                )

                return JsonResponse({
                    "status": "success",
                    "message": "Case study created successfully",
                    "id": case.id
                }, status=201)

        except IntegrityError as e:
            return JsonResponse({"status": "failed", "message": str(e)}, status=400)
        except Exception as e:
            return JsonResponse({"status": "failed", "message": str(e)}, status=400)


# UPDATE
class UpdateCaseStudyAPIView(auth_view):
    def put(self, request, case_study_id, *args, **kwargs):
        try:
            with transaction.atomic():
                case = CaseStudy.objects.filter(id=case_study_id).first()

                if not case:
                    return JsonResponse({"status": "failed", "message": "Case study not found"}, status=400)

                data = json.loads(request.body)

                case.title = data.get('title', case.title)
                case.industry = data.get('industry', case.industry)
                case.challenge = data.get('challenge', case.challenge)
                case.solution = data.get('solution', case.solution)
                case.result_metrics = data.get('result_metrics', case.result_metrics)
                case.is_active = data.get('is_active', case.is_active)

                case.save()

                return JsonResponse({
                    "status": "success",
                    "message": "Case study updated successfully"
                }, status=200)

        except IntegrityError as e:
            return JsonResponse({"status": "failed", "message": str(e)}, status=400)
        except Exception as e:
            return JsonResponse({"status": "failed", "message": str(e)}, status=400)


# DELETE
class DeleteCaseStudyAPIView(auth_view):
    def delete(self, request, case_study_id, *args, **kwargs):
        try:
            case = CaseStudy.objects.filter(id=case_study_id).first()

            if not case:
                return JsonResponse({"status": "failed", "message": "Case study not found"}, status=400)

            case.delete()

            return JsonResponse({
                "status": "success",
                "message": "Case study deleted successfully"
            }, status=200)

        except Exception as e:
            return JsonResponse({"status": "failed", "message": str(e)}, status=400)