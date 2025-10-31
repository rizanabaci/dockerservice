import requests
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import User
from .serializers import UserSerializer


SERVICE1_URL = "http://task-service-1:8001/api/hello/"

class ExternalServiceMixin:
    def call_external_service(self, url, method="GET", data=None, headers=None):
        try:
            if method.upper() == "GET":
                response = requests.get(url, headers=headers)
            
            if response.status_code in [200, 201]:
                return Response(response.json(), status=response.status_code)
            else:
                return Response(
                    {"error": f"Service call failed with {response.status_code}"},
                    status=status.HTTP_502_BAD_GATEWAY
                )

        except requests.exceptions.RequestException as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class CallService1View(ExternalServiceMixin, APIView):
  
    def get(self, request):
        return self.call_external_service(SERVICE1_URL)




class UserListCreateView(APIView):
    def get(self, request):
        users = User.objects.all()
        serializer = UserSerializer(users, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)