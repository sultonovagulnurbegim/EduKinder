from rest_framework import viewsets
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.decorators import action
from rest_framework.response import Response
from apps.employees.permissions import IsManagerOrReadOnly, IsOwnerOrManager
from apps.users.models import User
from apps.users.serializers import UserSerializer, UserCreateSerializer


class UsersViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all().order_by('-date_joined')
    serializer_class = UserSerializer

    def get_permissions(self):
        if self.action == 'create':
            permission_classes = [AllowAny]
        elif self.action in ['list', 'retrieve']:
            permission_classes = [IsManagerOrReadOnly]
        elif self.action in ['update', 'partial_update', 'destroy']:
            permission_classes = [IsOwnerOrManager]
        else:
            permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]

    def get_serializer_class(self):
        if self.action == 'create':
            return UserCreateSerializer
        return UserSerializer

    @action(detail=False, methods=['get'])
    def employees(self, request):
        employees = self.get_queryset().filter(user_type='employee')
        serializer = self.get_serializer(employees, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def parents(self, request):
        parents = self.get_queryset().filter(user_type='parent')
        serializer = self.get_serializer(parents, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def both_types(self, request):
        both = self.get_queryset().filter(user_type='both')
        serializer = self.get_serializer(both, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def change_user_type(self, request, pk=None):
        user = self.get_object()
        new_type = request.data.get('user_type')

        if new_type not in dict(User.USER_TYPES):
            return Response(
                {"error": "Wrong user_type"},
                status=400
            )

        user.user_type = new_type
        user.save()

        serializer = self.get_serializer(user)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def me(self, request):

        if not request.user.is_authenticated:
            return Response(
                {"error": "Not authenticated"},
                status=401
            )

        serializer = self.get_serializer(request.user)
        return Response(serializer.data)