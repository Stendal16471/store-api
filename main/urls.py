from django.urls import path
from . import views

urlpatterns = [
    path('products/', views.products_list_view, name='products-list'),
    path('products/<int:product_id>/', views.ProductDetailsView.as_view(),
         name='product-detail'),
    path('products/<int:product_id>/reviews/', views.ProductFilteredReviews.as_view(),
         name='product-filtered-reviews'),
]