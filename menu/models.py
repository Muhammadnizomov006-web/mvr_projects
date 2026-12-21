from django.db import models

# Create your models here.

class Category(models.Model):
    name = models.CharField("Nomi",max_length=100)
    class Meta:
        verbose_name = "Categoria"
        verbose_name_plural = "Categorialar"

    def __str__(self):
        return self.name




class Ovqatlar(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE,
                                 verbose_name="Categoria" ,
                                 related_name="Ovqatlar")
    name=models.CharField("Taom nomi",max_length=150)
    description = models.TextField("Tavsif-izoh",blank=True,null=True)
    price=models.PositiveIntegerField("Narxi",default=0)
    img = models.ImageField("Rasmi",upload_to='imgs', blank=True,null=True)
    mavjud=models.BooleanField("Mvjud",default=False)
    class Meta:
        verbose_name = "Taom"
        verbose_name_plural = "Taomlar"

    def __str__(self):
        return self.name

    
class Drinks(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE,
                                 verbose_name="Categoria",
                                 related_name="Ichimliklar",)
    label=models.CharField("Olchamlari",max_length=100)
    name=models.CharField("Ichimlik nomi ",max_length=150)
    description = models.TextField("Tavsif-izoh",blank=True,null=True)
    price=models.PositiveIntegerField("Narxi",default=0)
    img = models.ImageField("Rasmi",upload_to='imgs')
    mavjud=models.BooleanField("Mvjud",default=False)
    class Meta:
        verbose_name = "IChimlik"
        verbose_name_plural = "Ichimliklar"



    def __str__(self):
        return self.name

class Salatlar(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE,
                                 verbose_name = "Categoria",related_name="Salatlar")
    name=models.CharField("Salat nomi ",max_length=150)
    price=models.PositiveIntegerField("Narxi",default=0)
    description = models.TextField("Tavsif-izoh",blank=True,null=True)
    img = models.ImageField("Rasmi",upload_to='imgs')
    mavjud=models.BooleanField("Mvjud",default=False)
    class Meta:
        verbose_name = "Salat"
        verbose_name_plural = "Salatlar"

    def __str__(self):
        return self.name


class Mevalar(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE,
                                 verbose_name="Categoria",related_name="Mevalar")

    name=models.CharField("Meva nomi ",max_length=150)
    price=models.PositiveIntegerField("Narxi",default=0)
    description = models.TextField("Tavsif-izoh",blank=True,null=True)
    img = models.ImageField("Rasmi",upload_to='imgs')
    mavjud=models.BooleanField("Mvjud",default=False)
    class Meta:
        verbose_name = "Meva"
        verbose_name_plural = "Mevalar"

    def __str__(self):
        return self.name



class Myasnoy(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE,
                                 verbose_name="Categoria",related_name="Myasnoy")
    name=models.CharField("Myasnoy nomi ",max_length=150)
    price=models.PositiveIntegerField("Narxi",default=0)
    description = models.TextField("Tavsif-izoh",blank=True,null=True)
    img = models.ImageField("Rasmi",upload_to='imgs')
    mavjud=models.BooleanField("Mvjud",default=False)
    class Meta:
        verbose_name = "Myasnoy"
        verbose_name_plural = "Myasnoylar"

    def __str__(self):
        return self.name


















class Cheks(models.Model):
    stol=models.PositiveIntegerField(unique=True)
    items=models.JSONField(default=list)
    sanasi=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"Stol {self.stol}"

