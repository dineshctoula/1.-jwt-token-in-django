from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.http import HttpResponse

from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken

from .models import Profile   # ✅ FIXED IMPORT


# ---------------- REGISTER ----------------
@api_view(['POST'])
def register(request):
    username = request.data.get('username')
    password = request.data.get('password')
    role = request.data.get('role', 'user')

    if not username or not password:
        return Response({'error': 'Username and password required'}, status=400)

    if User.objects.filter(username=username).exists():
        return Response({'error': 'Username already exists'}, status=400)

    user = User.objects.create_user(username=username, password=password)

    Profile.objects.create(user=user, role=role)

    return Response({
        'message': 'User registered successfully',
        'role': role
    }, status=201)


# ---------------- LOGIN ----------------
from django.contrib.auth import authenticate
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken

from .models import Profile


@api_view(['POST'])
def login(request):
    username = request.data.get('username')
    password = request.data.get('password')

    user = authenticate(username=username, password=password)

    if user is None:
        return Response({"error": "Invalid credentials"}, status=401)

    # 🔥 SAFE PROFILE HANDLING
    try:
        profile = Profile.objects.get(user=user)
        role = profile.role
    except Profile.DoesNotExist:
        role = "user"  # default fallback

    refresh = RefreshToken.for_user(user)

    return Response({
        "message": "Login successful",
        "username": user.username,
        "role": role,
        "access": str(refresh.access_token),
        "refresh": str(refresh)
    }, status=200)


# ---------------- PUBLIC DASHBOARD ----------------
@api_view(['GET'])
def public_dashboard(request):
    return Response({
        "status": "success",
        "message": "Welcome to Public Dashboard 🚀",
        "data": {
            "total_users": User.objects.count(),
            "system_status": "Running"
        }
    })


# ---------------- PRIVATE DASHBOARD ----------------
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def private_dashboard(request):

    profile = Profile.objects.get(user=request.user)

    return Response({
        "status": "success",
        "message": f"Welcome {request.user.username} 🔐",
        "data": {
            "username": request.user.username,
            "role": profile.role
        }
    })


# ---------------- ROLE DASHBOARD ----------------
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard(request):

    # 🔐 Get authenticated user from token
    user = request.user

    try:
        profile = Profile.objects.get(user=user)

        if profile.role == 'admin':
            return Response({
                "dashboard": "Admin Dashboard",
                "username": user.username,
                "stats": "All system data"
            })

        return Response({
            "dashboard": "User Dashboard",
            "username": user.username,
            "stats": "Your personal data"
        })

    except Profile.DoesNotExist:
        return Response({
            "error": "Profile not found"
        }, status=404)

# ---------------- HOME ----------------
def home(request):
    return HttpResponse("API is running...")