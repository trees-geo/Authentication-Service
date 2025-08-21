from rest_framework.views import APIView
from .serializer import NewUserSerializer
from rest_framework.response import Response
from rest_framework import status, permissions

class NewUserView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = NewUserSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response({"message": "User registered", "id": user.id}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST) 

class UserProfile(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        print(request)
        user = request.user
        return Response({"message": f"Hello {user.username}!"}, status=status.HTTP_200_OK)
