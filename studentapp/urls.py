from django.urls import path
from .views import StudentApi,LoginAPI

urlpatterns = [
    path('student/', StudentApi.as_view(), name='student-api'),    
    path("login/",LoginAPI.as_view()),]