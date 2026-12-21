from rest_framework import serializers

from .models import *



class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields='__all__'



class  OvqatlarSerializer(serializers.ModelSerializer):
    class Meta:
        model =Ovqatlar
        fields= "__all__"



class DrinksSerializer(serializers.ModelSerializer):
    class Meta:
        model = Drinks
        fields="__all__"



class SalatlarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Salatlar
        fields="__all__"




class MevalarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mevalar
        fields="__all__"




class MyasnoySerializer(serializers.ModelSerializer):
    class Meta:
        model = Myasnoy
        fields="__all__"







class ChekItemSerializer(serializers.Serializer):
    """Buyurtmadagi bitta taom/ichimlik."""
    id = serializers.CharField()
    name = serializers.CharField()
    price = serializers.IntegerField(min_value=0)
    qty = serializers.IntegerField(min_value=1)
    picture = serializers.CharField(required=False, allow_blank=True)
    kilo = serializers.CharField(required=False, allow_blank=True)
    type = serializers.CharField(required=False, allow_blank=True)
    description = serializers.CharField(required=False, allow_blank=True, allow_null=True)


class ChekSerializer(serializers.ModelSerializer):
    stol = serializers.IntegerField(min_value=1, max_value=32)
    items = ChekItemSerializer(many=True)

    class Meta:
        model = Cheks
        fields = ("stol", "items", "sanasi")
        read_only_fields = ("sanasi",)

    def validate_stol(self, value):
        if not 1 <= value <= 32:
            raise serializers.ValidationError("Stol raqami 1 dan 32 gacha bo'lishi kerak.")
        return value











































