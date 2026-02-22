from django.urls import path
from . import views

urlpatterns = [
    path('products/', views.ProductAPIView.as_view(), name="products"),
    path('product/<int:pk>', views.ProductDetailView.as_view(), name='product'),

    path("reviews/", views.ReviewView.as_view(), name="review"),
    path("review/<int:pk>/", views.ReviewDetailView.as_view()),
    path('product/<int:product_pk>/reviews/', views.ReviewListView.as_view(), name='product-reviews'),


    path("tags/", views.Tagview.as_view()),

    path("category/", views.CategoryView.as_view()),
]