from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.RegisterView.as_view(), name='register'),
    path('profile/', views.ProfileView.as_view(), name='profile'),
    path('workers/', views.WorkerListView.as_view(), name='worker-list'),
    path('workers/<int:pk>/approve/', views.ApproveWorkerView.as_view(), name='approve-worker'),
]