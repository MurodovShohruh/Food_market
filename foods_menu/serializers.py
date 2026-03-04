from rest_framework import serializers
from .models import *

class ComboSerializer(serializers.ModelSerializer):
    class Meta:
        model = Combo
        fields = '__all__'

class ShirinlikSerializer(serializers.ModelSerializer):
    class Meta:
        model = Shirinlik
        fields = '__all__'

class SalatSerializer(serializers.ModelSerializer):
    class Meta:
        model = Salat
        fields = '__all__'

class Drinkserializers(serializers.ModelSerializer):
    class Meta:
        model = Drink
        fields = '__all__'

class DrinkCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = DrinkCategory
        fields = ['id', 'name', 'slug']

class IngredientSerializers(serializers.ModelSerializer):
    class Meta:
        model = Ingredient
        fields = '__all__'

class PizzaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pizza
        fields = '__all__'

class PizzaSizeSerializer(serializers.ModelSerializer):
    class Meta:
        model = PizzaSize
        fields = '__all__'

class ProductCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductCategory
        fields = '__all__'

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

# serializers.py
from rest_framework import serializers
from .models import OrderItem, Order
from django.contrib.contenttypes.models import ContentType


class OrderItemSerializer(serializers.ModelSerializer):
    # product_ref orqali umumiy ma'lumot olish
    product_name = serializers.SerializerMethodField()
    product_image = serializers.SerializerMethodField()

    class Meta:
        model = OrderItem
        fields = [
            'id',
            'content_type',
            'object_id',
            'product_name',
            'product_image',
            'quantity',
            'price'
        ]
        read_only_fields = ['id', 'price']  # price backendda hisoblanadi

    def get_product_name(self, obj):
        # polymorphic product_ref dan nom olish
        if obj.product_ref:
            return str(obj.product_ref)
        return "Noma'lum mahsulot"

    def get_product_image(self, obj):
        # polymorphic orqali rasm olish (agar modelda image bo'lsa)
        if obj.product_ref and hasattr(obj.product_ref, 'image') and obj.product_ref.image:
            return obj.product_ref.image.url
        return None  # yoki placeholder URL


class OrderCreateSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, write_only=True)

    class Meta:
        model = Order
        fields = ['id', 'items', 'address', 'phone', 'notes', 'total_amount']
        read_only_fields = ['id', 'total_amount']

    def create(self, validated_data):
        items_data = validated_data.pop('items')
        user = self.context['request'].user if self.context['request'].user.is_authenticated else None

        order = Order.objects.create(
            user=user,
            total_amount=0,
            address=validated_data.get('address', ''),
            phone=validated_data.get('phone', ''),
            notes=validated_data.get('notes', '')
        )

        total = 0
        # OrderCreateSerializer ichida create metodini o'zgartiring
        for item_data in items_data:
            product_name = item_data.get('product_name')
            if not product_name:
                raise serializers.ValidationError("Mahsulot nomi bo'sh bo'lmasligi kerak")
            
            # Bir nechta modeldan qidirish (masalan)
            product = None
            for model in [Pizza, Combo, Product, Drink, Salat, Shirinlik]:
                try:
                    product = model.objects.get(name__iexact=product_name)
                    break
                except model.DoesNotExist:
                    continue
            
            if not product:
                raise serializers.ValidationError(f"Mahsulot topilmadi: {product_name}")
            
            OrderItem.objects.create(
                order=order,
                content_type=ContentType.objects.get_for_model(product),
                object_id=product.id,
                quantity=item_data['quantity'],
                price=product.price
            )
            
        order.total_amount = total
        order.save(update_fields=['total_amount'])

        return order