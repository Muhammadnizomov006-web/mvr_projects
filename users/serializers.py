from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from rest_framework.validators import UniqueValidator

User = get_user_model()

class SuperUserSerializer(serializers.ModelSerializer):
    username = serializers.CharField(
        validators=[UniqueValidator(
            queryset=User.objects.all(),
            message="Bu username band, boshqasini tanlang.",
        )]
    )

    password = serializers.CharField(write_only=True)
    password2 = serializers.CharField(write_only=True)
    class Meta:
        model= User
        fields = ("id", "username", "email", "password", "password2")

    def validate(self,data):
        if data["password"]!= data["password2"]:
            raise serializers.ValidationError("Parol notogi bir hil emas !!!?? ")
        # validate_password(data["password"])
        return data
    def create(self, validated_data):
        validated_data.pop("password2")
        password = validated_data.pop("password")
        return User.objects.create_superuser(password=password,**validated_data,)


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ("id", "username", "password", "email", "is_staff","is_superuser")








class OldPasswordChangeSerializer(serializers.ModelSerializer):
    old_password = serializers.CharField(write_only=True)
    new_password = serializers.CharField(write_only=True)
    new_password2 = serializers.CharField(write_only=True)
    def validate_old_password(self):
        user=self.context["request"].user
        if not user.check.password(value):
            raise serializers.ValidationError("Parol xato !!!???... ")
        return value
    def validate(self, data):
        if data["new_password"]!= data["new_password2"]:
            raise serializers.ValidationError("Parol bir xil emas !!!?? ")
        if data["new_password"]== data["old_password"]:
            raise serializers.ValidationError("Parol eskisidan farq qilishi kerak . ")
        validate_password(data["new_password"],self.context["request"].user)
        return data
    
