from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType


class Ingredient(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        verbose_name = "Ingredient"
        verbose_name_plural = "Ingredientlar"

    def __str__(self):
        return self.name


# Umumiy mahsulot uchun bazaviy abstrakt model (ixtiyoriy, lekin tavsiya etiladi)
class BaseProduct(models.Model):
    name = models.CharField(max_length=255, verbose_name="Nomi")
    description = models.TextField(blank=True, verbose_name="Tavsifi")
    image = models.ImageField(upload_to='products/', verbose_name="Rasmi")
    price = models.DecimalField(
        max_digits=12,
        decimal_places=0,
        verbose_name="Narxi",
        validators=[MinValueValidator(0)]
    )
    is_available = models.BooleanField(default=True, verbose_name="Sotuvda bormi?")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

    def __str__(self):
        return self.name


# Pizza
class Pizza(BaseProduct):
    BADGE_CHOICES = (
        ('new', 'Yangi'),
        ('hit', 'Hit'),
        ('none', 'Hech qaysi'),
    )

    ingredients = models.ManyToManyField(Ingredient, blank=True, verbose_name="Masalliqlar")
    badge = models.CharField(max_length=10, choices=BADGE_CHOICES, default='none', verbose_name="Belgi")

    class Meta:
        verbose_name = "Pitsa"
        verbose_name_plural = "Pitsalar"


class PizzaSize(models.Model):
    SIZE_CHOICES = (
        ('S', 'Kichik'),
        ('M', 'O‘rta'),
        ('L', 'Katta'),
    )

    pizza = models.ForeignKey(Pizza, on_delete=models.CASCADE, related_name='sizes')
    size = models.CharField(max_length=1, choices=SIZE_CHOICES)
    price = models.DecimalField(max_digits=12, decimal_places=0)

    class Meta:
        unique_together = ['pizza', 'size']

    def __str__(self):
        return f"{self.pizza.name} — {self.get_size_display()}"


# Combo
class ComboCategory(models.Model):
    name = models.CharField(max_length=100, verbose_name="Kategoriya nomi")

    class Meta:
        verbose_name = "Kombo kategoriyasi"
        verbose_name_plural = "Kombo kategoriyalari"

    def __str__(self):
        return self.name


class Combo(BaseProduct):
    category = models.ForeignKey(ComboCategory, on_delete=models.SET_NULL, null=True, verbose_name="Kategoriya")
    old_price = models.DecimalField(max_digits=12, decimal_places=0, null=True, blank=True, verbose_name="Eski narx")
    discount_percent = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name="Chegirma %")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib raqami")

    class Meta:
        verbose_name = "Kombo"
        verbose_name_plural = "Kombolar"
        ordering = ['order']

    @property
    def has_discount(self):
        return self.old_price is not None and self.old_price > self.price


# Ichimliklar
class DrinkCategory(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=120, unique=True)

    class Meta:
        verbose_name = "Ichimlik kategoriyasi"
        verbose_name_plural = "Ichimlik kategoriyalari"

    def __str__(self):
        return self.name


class Drink(BaseProduct):
    category = models.ForeignKey(DrinkCategory, on_delete=models.CASCADE, related_name='drinks')
    volume = models.CharField(max_length=50, blank=True, verbose_name="Hajmi (masalan, 1 L)")


# Salatlar
class Salat(BaseProduct):
    class Meta:
        verbose_name = "Salat"
        verbose_name_plural = "Salatlar"


# Shirinliklar (Desertlar)
class Shirinlik(BaseProduct):
    is_hit = models.BooleanField(default=False, verbose_name="Hit")
    is_new = models.BooleanField(default=False, verbose_name="Yangi")

    class Meta:
        verbose_name = "Shirinlik"
        verbose_name_plural = "Shirinliklar"


# Umumiy mahsulotlar (Gazaklar va boshqalar)
class ProductCategory(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=120, unique=True)

    class Meta:
        verbose_name = "Mahsulot kategoriyasi"
        verbose_name_plural = "Mahsulot kategoriyalari"

    def __str__(self):
        return self.name


class Product(BaseProduct):
    category = models.ForeignKey(ProductCategory, on_delete=models.SET_NULL, null=True, related_name='products')
    is_new = models.BooleanField(default=False, verbose_name="Yangi")


# Buyurtma modellari
class Order(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Kutilmoqda'),
        ('processing', 'Tayyorlanmoqda'),
        ('on_delivery', 'Yo‘lda'),
        ('delivered', 'Yetkazib berildi'),
        ('cancelled', 'Bekor qilindi'),
    )

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    total_amount = models.DecimalField(max_digits=14, decimal_places=0, default=0)
    address = models.TextField(blank=True, verbose_name="Yetkazib berish manzili")
    phone = models.CharField(max_length=20, blank=True, verbose_name="Telefon raqami")
    notes = models.TextField(blank=True, verbose_name="Qo'shimcha izohlar")

    class Meta:
        verbose_name = "Buyurtma"
        verbose_name_plural = "Buyurtmalar"

    def __str__(self):
        return f"Buyurtma #{self.id} — {self.created_at.strftime('%d.%m.%Y %H:%M')}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')

    # Polymorphic aloqa (bir nechta turdagi mahsulotlar uchun)
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    product_ref = GenericForeignKey('content_type', 'object_id')

    quantity = models.PositiveIntegerField(default=1, validators=[MinValueValidator(1)])
    price = models.DecimalField(max_digits=12, decimal_places=0)  # buyurtma vaqtidagi narx

    class Meta:
        verbose_name = "Buyurtma elementi"
        verbose_name_plural = "Buyurtma elementlari"

    def __str__(self):
        return f"{self.quantity} × {self.product_ref}"

    @property
    def subtotal(self):
        return self.quantity * self.price