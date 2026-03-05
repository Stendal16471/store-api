from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from rest_framework import status

from main.serializers import ReviewSerializer, ProductListSerializer, ProductDetailsSerializer
from main.models import Product, Review


@api_view(['GET'])
def products_list_view(request):
    """реализуйте получение всех товаров из БД
    реализуйте сериализацию полученных данных
    отдайте отсериализованные данные в Response"""
    products = Product.objects.all()
    serializer = ProductListSerializer(products, many=True)
    return Response(serializer.data)


class ProductDetailsView(APIView):
    def get(self, request, product_id):
        """реализуйте получение товара по id, если его нет, то выдайте 404
        реализуйте сериализацию полученных данных
        отдайте отсериализованные данные в Response"""
        product = get_object_or_404(Product, id=product_id)
        serializer = ProductDetailsSerializer(product)
        return Response(serializer.data)


# доп задание:
class ProductFilteredReviews(APIView):
    def get(self, request, product_id):
        product = get_object_or_404(Product, id=product_id)
        reviews = product.reviews.all()

        mark = request.GET.get('mark')
        if mark:
            try:
                mark = int(mark)
                if 1 <= mark <= 5:
                    reviews = reviews.filter(mark=mark)
                else:
                    # Если число вне диапазона 1-5 — возвращаем 400
                    return Response(
                        {"error": "Оценка должна быть от 1 до 5"},
                        status=status.HTTP_400_BAD_REQUEST
                    )
            except ValueError:
                # Если не число — тоже 400 с понятным сообщением
                return Response(
                    {"error": "Параметр 'mark' должен быть целым числом"},
                    status=status.HTTP_400_BAD_REQUEST
                )

        serializer = ReviewSerializer(reviews, many=True)
        return Response(serializer.data)
