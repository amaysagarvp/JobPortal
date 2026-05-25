from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register('jobs', views.JobViewSet, basename='job')
router.register('categories', views.CategoryViewSet, basename='category')

urlpatterns = [
    path('', include(router.urls)),
    path('applications/', views.ApplicationListView.as_view(), name='applications'),
    path('jobs/<int:job_id>/apply/', views.ApplyToJobView.as_view(), name='apply-job'),
    path('applications/<int:pk>/update/', views.UpdateApplicationStatusView.as_view(), name='update-application'),
]