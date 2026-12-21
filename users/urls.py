
from django.urls import path,include
from rest_framework import routers


from .views import *

# router =routers.DefaultRouter()
# router.register(r"register",RegisterView,basename="register")
# router.register("login",LoginView,basename="login")
# router.register("logout",LogoutView,basename="logout")
# router.register("shaxsiy",OzmalView,basename="shaxsiy")




urlpatterns = [
    path("register/", RegisterView.as_view()),
    path("login/", LoginView.as_view()),
    path("logout/", LogoutView.as_view()),
    path("shaxsiy/", OzmalView.as_view()),
    path("auth/oldpasword/",OldPasswordView.as_view()),
    path("add-summ/",SummaQoshish.as_view()),

]
