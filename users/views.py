from rest_framework import viewsets, mixins
from rest_framework.permissions import IsAuthenticated
from users.serializers import UserCreateSerializer, UserUpdateReadSerializer
from django.contrib.auth.models import User
# Create your views here.

class UserViewSet(viewsets.GenericViewSet,
                  mixins.ListModelMixin,
                  mixins.CreateModelMixin,
                  mixins.UpdateModelMixin,
                  mixins.RetrieveModelMixin):
    
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        request = self.request

        qs = User.objects.filter(username=request.user.username)
        return qs

    def get_serializer_class(self):
        if self.action == 'create':
            return UserCreateSerializer
        return UserUpdateReadSerializer