# vpn_service/urls.py
from django.urls import path
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import permissions

class TestProfileListView(APIView):
    """
    Тестовый эндпоинт для получения списка профилей VPN
    """
    permission_classes = (permissions.IsAuthenticated,) # <--- Требуется аутентификация
    def get(self, request):
        return Response({"profiles": []})

urlpatterns = [
    path('profiles/', TestProfileListView.as_view(), name='profile-list'), # <--- Добавляем тестовый путь
]