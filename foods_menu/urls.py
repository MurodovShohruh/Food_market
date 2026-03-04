from django.urls import path
from .views import *

urlpatterns = [
    path('orders/create/', CreateOrderView.as_view(), name='create-order'),
    path("combo/", UserComboListView.as_view(), name='combo_list'),
    path('shirinlik/', UserShirinlikListView.as_view(), name='shirinlik_list'),
    path('salat/', UserSalatListView.as_view(), name='salat_list'),
    path('drink/', UserDrinkListView.as_view(), name='drink_list'),
    path('ingredient/', UserIngredientListView.as_view(), name='ingredient_list'),
    path('pizza/', UserPizzaListView.as_view(), name='pizza_list'),
    path('pizza-size/', UserPizzaSizeListView.as_view(), name='pizza_size_list'),
    path('product/', UserProductListView.as_view(), name='product_list'),
]