from .serializers import *
from rest_framework import generics
from rest_framework.permissions import AllowAny

class UserComboListView(generics.ListAPIView):
    queryset = Combo.objects.all()
    serializer_class = ComboSerializer
    permission_classes = [AllowAny]

class UserShirinlikListView(generics.ListAPIView):
    queryset = Shirinlik.objects.all()
    serializer_class = ShirinlikSerializer
    permission_classes = [AllowAny]

class UserSalatListView(generics.ListAPIView):
    queryset = Salat.objects.all()
    serializer_class = SalatSerializer
    permission_classes = [AllowAny]

class UserDrinkListView(generics.ListAPIView):
    queryset = Drink.objects.all()
    serializer_class = Drinkserializers
    permission_classes = [AllowAny]

class UserIngredientListView(generics.ListAPIView):
    queryset = Ingredient.objects.all()
    serializer_class = IngredientSerializers
    permission_classes = [AllowAny]

class UserPizzaListView(generics.ListAPIView):
    queryset = Pizza.objects.all()
    serializer_class = PizzaSerializer
    permission_classes = [AllowAny]

class UserPizzaSizeListView(generics.ListAPIView):
    queryset = PizzaSize.objects.all()
    serializer_class = PizzaSizeSerializer
    permission_classes = [AllowAny]

class UserProductListView(generics.ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .serializers import OrderCreateSerializer

class CreateOrderView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]  # login bo'lsa majburiy, bo'lmasa ham ruxsat (siz xohlagancha o'zgartir)

    def post(self, request):
        serializer = OrderCreateSerializer(
            data=request.data,
            context={'request': request}
        )
        
        if serializer.is_valid():
            order = serializer.save()
            return Response({
                "message": "Buyurtma muvaffaqiyatli qabul qilindi!",
                "order_id": order.id,
                "total": order.total_amount
            }, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)