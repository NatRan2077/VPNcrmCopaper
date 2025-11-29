# core_auth/urls.py
from django.urls import path
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import permissions # Добавляем для демонстрации

class TestRegisterView(APIView):
    """
    Тестовый эндпоинт для регистрации
    """
    permission_classes = (permissions.AllowAny,)
    def post(self, request):
        return Response({"message": "Test Registration endpoint reached"})

urlpatterns = [
    # path('register/', views.RegisterView.as_view(), name='register'),
    # path('login/', views.LoginView.as_view(), name='login'),
    path('register/', TestRegisterView.as_view(), name='register'),
]