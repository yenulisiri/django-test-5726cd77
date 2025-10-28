from django.urls import path
from . import views
from rest_framework.urlpatterns import format_suffix_patterns

urlpatterns = [
    path('', views.api_root),
    path('calculations/', views.CalculationList.as_view(), name='calculation-list'),
    path('calculations/<int:pk>/', views.CalculationDetail.as_view(), name='calculation-detail'),
]

urlpatterns = format_suffix_patterns(urlpatterns)