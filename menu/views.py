
from django.shortcuts import render
from rest_framework import viewsets, permissions
from rest_framework.authentication import TokenAuthentication
from rest_framework.parsers import FormParser, JSONParser,MultiPartParser
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.views import APIView

from  .models import *
from .serializers import *
from users.permission import SuperUserOnly
from rest_framework.response import Response

# Create your views here.






class BaeMenuViewset(viewsets.ModelViewSet):
    authentication_classes = [TokenAuthentication]
    permission_classes = [SuperUserOnly]
    parser_classes = [MultiPartParser,FormParser,JSONParser]





class CategoryViewset(BaeMenuViewset):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer



class OvqatlarViewset(BaeMenuViewset):
    queryset = Ovqatlar.objects.all()
    serializer_class = OvqatlarSerializer



class DrinksViewset(BaeMenuViewset):
    queryset = Drinks.objects.all()
    serializer_class = DrinksSerializer


class SalatlarViewset(BaeMenuViewset):
    queryset = Salatlar.objects.all()
    serializer_class = SalatlarSerializer

class MevalarViewset(BaeMenuViewset):
    queryset = Mevalar.objects.all()
    serializer_class = MevalarSerializer



class MyasnoyViewset(BaeMenuViewset):
    queryset = Myasnoy.objects.all()
    serializer_class = MyasnoySerializer



















class CheksListViewset(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]
    def get(self,request):
        return Response({str(o.stol): o.items for o in Cheks.objects.all()})


class CheksDetailViewset(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]

    def put(self, request, stol):
        items = request.data.get("items", [])
        if not isinstance(items, list):
            return Response({"detail": "items ro'yxat bo'lishi kerak"}, status=400)

        # Bo'sh ro'yxat = stol bo'shadi
        if not items:
            Cheks.objects.filter(stol=stol).delete()
            return Response({"ok": True})

        # Tekshirish (serializer faqat tekshiradi, saqlamaydi)
        serializer = ChekSerializer(data={"stol": stol, "items": items})
        serializer.is_valid(raise_exception=True)

        # Bazaga yozish
        Cheks.objects.update_or_create(stol=stol, defaults={"items": items})
        return Response({"ok": True})










