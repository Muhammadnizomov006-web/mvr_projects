

from django.urls import path,include
from rest_framework import routers,serializers
from .views import *



router=routers.DefaultRouter()
router.register(r"category",CategoryViewset)
router.register(r"ovqatlar",OvqatlarViewset)
router.register(r"ichimliklar",DrinksViewset)
router.register(r"salatlar",SalatlarViewset)
router.register(r"meva",MevalarViewset)
router.register(r"myasnoy",MyasnoyViewset)


urlpatterns = [
    path("",include(router.urls)),
    path("cheks/", CheksListViewset.as_view()),
    path("cheks/<int:stol>/", CheksDetailViewset.as_view()),
]

