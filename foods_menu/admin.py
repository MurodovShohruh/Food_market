from django.contrib import admin
from .models import *

admin.site.register(Combo)
admin.site.register(ComboCategory)
admin.site.register(Ingredient)
admin.site.register(Pizza)
admin.site.register(Shirinlik)
admin.site.register(Salat)
admin.site.register(DrinkCategory)
admin.site.register(Drink)
admin.site.register(PizzaSize)
admin.site.register(ProductCategory)
admin.site.register(Product)

#
# @admin.register(Combo)
# class ComboAdmin(admin.ModelAdmin):
#     # Ro'yxatda ko'rinadigan ustunlar
#     list_display = ('title', 'price', 'old_price', 'discount_percent', 'is_active', 'order')
#
#     # Qidiruv maydonlari
#     search_fields = ('title', 'description')
#
#     # Filtrlash imkoniyati
#     list_filter = ('is_active',)
#
#     # Ro'yxatning o'zida tahrirlash imkoniyati (tezkor o'zgartirish uchun)
#     list_editable = ('price', 'old_price', 'discount_percent', 'is_active', 'order')
#
#     # Fieldset orqali ma'lumotlarni guruhlash
#     fieldsets = (
#         ("Asosiy ma'lumotlar", {
#             'fields': ('title', 'description', 'image')
#         }),
#         ("Narx va Chegirmalar", {
#             'fields': ('price', 'old_price', 'discount_percent'),
#             'description': "Chegirma foizi qizil belgida ko'rinadi."
#         }),
#         ("Holat va Tartib", {
#             'fields': ('is_active', 'order'),
#         }),
#     )
#
#     # Rasm yuklanganda admin panelda prevyu (ko'rinish) chiqarish uchun (ixtiyoriy)
#     readonly_fields = ('display_image',)
#
#     def display_image(self, obj):
#         if obj.image:
#             from django.utils.html import format_html
#             return format_html('<img src="{}" width="100" />', obj.image.url)
#         return "Rasm yo'q"
#
#     display_image.short_description = "Hozirgi rasm"