from django.urls import path
from . import views

urlpatterns = [
    path('read_case_study/', views.ReadCaseStudyAPIView.as_view(), name='read-case-study'),
    path('create_case_study/', views.CreateCaseStudyAPIView.as_view(), name='create-case-study'),
    path('update_case_study/<int:case_study_id>/', views.UpdateCaseStudyAPIView.as_view(), name='update-case-study'),
    path('delete_case_study/<int:case_study_id>/', views.DeleteCaseStudyAPIView.as_view(), name='delete-case-study'),
]


