from rest_framework import status
from rest_framework.authtoken.models import Token
from django.db import transaction
from rest_framework.response import Response
from rest_framework.views import APIView
from django.contrib.auth import get_user_model
from .serializers import *
from rest_framework.generics import ListAPIView
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.permissions import IsAuthenticated
from .permission import UsersOnly,IsSuperUser
from rest_framework.authentication import TokenAuthentication
from.models import Profile
from django.db.models import F
# Create your views here.

User = get_user_model()


class LoginView(ObtainAuthToken):
    pass


class RegisterView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [UsersOnly]

    def post(self,request):
        serializer=SuperUserSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        data=serializer.validated_data.copy()
        data.pop("password2")
        password=data.pop("password")

        with transaction.atomic():
            if not User.objects.exists():
                user=User.objects.create_superuser(password=password,**data)
            else:
                user=User.objects.create_user(password=password,**data)
            token, _ = Token.objects.get_or_create(user=user)
            return Response(
                {**UserSerializer(user).data,"token":token.key},
                status=status.HTTP_201_CREATED

            )


class LogoutView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self,request):
        if request.auth:
            request.auth.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)





class OzmalView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]
    def get(self,request):
        return Response(UserSerializer(request.user).data)

class OldPasswordView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self,request):
        serializer=OldPasswordChangeSerializer(data=request.data,context={"request":request})
        serializer.is_valid(raise_exception=True)
        user=request.user
        user.set_password(serializer.validated_data["new_password"])
        user.save()
        Token.objects.filter(user=user).delete()
        token=Token.objects.create(user=user)
        return Response({"detail":"Parol Ozgartirildi","token":token.key})


class UserListView(ListAPIView):
    """Foydalanuvchilar ro'yxati (faqat superuser). /api/users/ 404 shuning uchun edi."""
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsSuperUser]
    serializer_class = UserSerializer
    queryset = User.objects.all().order_by("-is_superuser", "username")









class SummaQoshish(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]
    def post(self,request):
        code = str(request.data.get("code", "")).strip()
        try:
            amount = int(request.data.get("amount", 0))
        except (TypeError, ValueError):
            return Response({"detail":"Summa notogri"},status=400)
        if not code or amount <= 0:
            return Response({"detail": "Ma'lumot noto'g'ri"}, status=400)


        updated = Profile.objects.filter(code=code).update(summa=F("summa") + amount)
        if not updated:
            # 0 qator yangilandi = bunday kodli user yo'q.
            return Response({"detail": "Bunday foydalanuvchi topilmadi"}, status=404)
        return Response({"ok": True})
















