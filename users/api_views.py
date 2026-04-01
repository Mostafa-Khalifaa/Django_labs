from rest_framework.decorators     import api_view, permission_classes, authentication_classes
from rest_framework.response       import Response
from rest_framework.authtoken.models import Token
from rest_framework.permissions    import AllowAny, IsAuthenticated
from rest_framework.authentication import TokenAuthentication

from django.contrib.auth           import authenticate
from django.contrib.auth.models    import User

from .serializers import RegisterSerializer, LoginSerializer, UserSerializer


@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        user= serializer.save()
        token, _= Token.objects.get_or_create(user=user)
        return Response({
            'message': 'User registered successfully',
            'token':   token.key,
            'user':    UserSerializer(user).data,
        }, status=201)
    return Response(serializer.errors, status=400)


@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):
    serializer = LoginSerializer(data=request.data)
    if serializer.is_valid():
        user = authenticate(
            username = serializer.validated_data['username'],
            password = serializer.validated_data['password'],
        )
        if user:
            token, _ = Token.objects.get_or_create(user=user)
            return Response({
                'token':    token.key,
                'username': user.username,
            })
        return Response(
            {'error': 'Wrong username or password'},
            status=400
        )
    return Response(serializer.errors, status=400)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
@authentication_classes([TokenAuthentication])
def logout(request):
    request.user.auth_token.delete()
    return Response({'message': 'Logged out successfully'})