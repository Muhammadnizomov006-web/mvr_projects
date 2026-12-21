from django.contrib import admin
from .models import *
# Register your models here.

admin.site.register(Category)

@admin.register(Ovqatlar)
class OvqatAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "price", "mavjud")

admin.site.register(Drinks)
admin.site.register(Salatlar)

@admin.register(Mevalar)
class MevalarAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "price", "mavjud")

admin.site.register(Myasnoy)

