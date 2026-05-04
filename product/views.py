import json
from django.http import JsonResponse
from django.views import View
from django.db import transaction, IntegrityError
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from common.views import AuthorizedAPIView as auth_view
from .models import Product, ProductSpecification, ProductApplication
from category.models import Category


# READ
class ReadProductAPIView(auth_view):
    def get(self, request, *args, **kwargs):
        try:
            product_id = request.GET.get('product_id')
            category_id = request.GET.get('category_id')
            
            if product_id:
                product = Product.objects.filter(id=product_id).first()
                if not product:
                    return JsonResponse({"status": "failed", "message": "Product not found"}, status=400)

                return JsonResponse({
                    "status": "success",
                    "data": self.__serialize(product)
                }, status=200)
            
            if category_id:
                products = Product.objects.select_related("category").filter(
                    category__category_id = category_id
                )
                if not products:
                    return JsonResponse({"status": "failed", "message": "No Product found for this category"})
                return JsonResponse({"status": "success", "data": [self.__serialize(product) for product in products]})
            
            if not product_id and not category_id:
                data = [self.__serialize(obj) for obj in Product.objects.all()]

                return JsonResponse({
                    "status": "success",
                    "data": data
                }, status=200)

            

        except Exception as e:
            return JsonResponse({"status": "failed", "message": str(e)}, status=400)

    def __serialize(self, obj):
        return {
            "id": obj.id,
            "product_name": obj.product_name,
            "category_id": obj.category.id if obj.category else None,
            "category_name": obj.category.category_name if obj.category else None,
            "short_description": obj.short_description,
            "product_brief": obj.product_brief,
            "tags": obj.tags,
            "hero_image": obj.hero_image.url if obj.hero_image else None,
            "showcase_image": obj.showcase_image.url if obj.showcase_image else None,
            "datasheet_url": obj.datasheet_url,
            "user_manual_url": obj.user_manual_url,
            "is_active": obj.is_active,
            "created_at": obj.created_at,
            "updated_at": obj.updated_at,

            "specifications": [
                {"label": s.label, "value": s.value}
                for s in obj.specifications.all()
            ],

            "applications": [
                {"name": a.name, "image": a.image.url if a.image else None}
                for a in obj.applications.all()
            ]
        }


# CREATE
class CreateProductAPIView(auth_view):
    def post(self, request, *args, **kwargs):
        try:
            with transaction.atomic():
                data = json.loads(request.body)

                product_name = data.get('product_name')
                category_id = data.get('category_id')

                if not product_name or not category_id:
                    return JsonResponse({
                        "status": "failed",
                        "message": "product_name and category_id are required"
                    }, status=400)

                category = Category.objects.filter(id=category_id).first()
                if not category:
                    return JsonResponse({"status": "failed", "message": "Category not found"}, status=400)

                product = Product.objects.create(
                    product_name=product_name,
                    category=category,
                    short_description=data.get('short_description'),
                    product_brief=data.get('product_brief'),
                    tags=data.get('tags'),
                    datasheet_url=data.get('datasheet_url'),
                    user_manual_url=data.get('user_manual_url'),
                    hero_image=data.get('hero_image_url'),
                    showcase_image=data.get('showcase_image_url'),
                    is_active=data.get('is_active', True)
                )

                # Specifications
                for spec in data.get('specifications', []):
                    ProductSpecification.objects.create(
                        product=product,
                        label=spec.get('label'),
                        value=spec.get('value')
                    )

                # Applications
                for app in data.get('applications', []):
                    ProductApplication.objects.create(
                        product=product,
                        name=app.get('name')
                    )

                return JsonResponse({
                    "status": "success",
                    "message": "Product created successfully",
                    "id": product.id
                }, status=201)

        except IntegrityError as e:
            return JsonResponse({"status": "failed", "message": str(e)}, status=400)
        except Exception as e:
            return JsonResponse({"status": "failed", "message": str(e)}, status=400)


# UPDATE
class UpdateProductAPIView(auth_view):
    def put(self, request, product_id, *args, **kwargs):
        try:
            with transaction.atomic():
                product = Product.objects.filter(id=product_id).first()

                if not product:
                    return JsonResponse({"status": "failed", "message": "Product not found"}, status=400)

                data = json.loads(request.body)

                if data.get('category_id'):
                    category = Category.objects.filter(id=data.get('category_id')).first()
                    if not category:
                        return JsonResponse({"status": "failed", "message": "Category not found"}, status=400)
                    product.category = category

                product.product_name = data.get('product_name', product.product_name)
                product.short_description = data.get('short_description', product.short_description)
                product.product_brief = data.get('product_brief', product.product_brief)
                product.tags = data.get('tags', product.tags)
                product.datasheet_url = data.get('datasheet_url', product.datasheet_url)
                product.user_manual_url = data.get('user_manual_url', product.user_manual_url)
                
                if 'hero_image_url' in data:
                    product.hero_image = data.get('hero_image_url')
                if 'showcase_image_url' in data:
                    product.showcase_image = data.get('showcase_image_url')
                    
                product.is_active = data.get('is_active', product.is_active)

                product.save()

                # Replace specifications
                if 'specifications' in data:
                    product.specifications.all().delete()
                    for spec in data.get('specifications', []):
                        ProductSpecification.objects.create(
                            product=product,
                            label=spec.get('label'),
                            value=spec.get('value')
                        )

                # Replace applications
                if 'applications' in data:
                    product.applications.all().delete()
                    for app in data.get('applications', []):
                        ProductApplication.objects.create(
                            product=product,
                            name=app.get('name')
                        )

                return JsonResponse({
                    "status": "success",
                    "message": "Product updated successfully"
                }, status=200)

        except Exception as e:
            return JsonResponse({"status": "failed", "message": str(e)}, status=400)


# DELETE
class DeleteProductAPIView(auth_view):
    def delete(self, request, product_id, *args, **kwargs):
        try:
            product = Product.objects.filter(id=product_id).first()

            if not product:
                return JsonResponse({"status": "failed", "message": "Product not found"}, status=400)

            product.delete()

            return JsonResponse({
                "status": "success",
                "message": "Product deleted successfully"
            }, status=200)

        except Exception as e:
            return JsonResponse({"status": "failed", "message": str(e)}, status=400)