from rest_framework.generics import GenericAPIView
from rest_framework.mixins import (RetrieveModelMixin, CreateModelMixin, ListModelMixin, UpdateModelMixin, DestroyModelMixin)
from rest_framework.response import Response
from .models import *
from rest_framework import status
from .serializers import *
from rest_framework.permissions import IsAuthenticated


class ProductAPIView(RetrieveModelMixin,
                    CreateModelMixin,
                    ListModelMixin,
                    UpdateModelMixin,
                    DestroyModelMixin,
                    GenericAPIView):

    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    def get(self, request, pk=None, *args, **kwargs):
        if pk:
            return self.retrieve(request, *args, **kwargs)
        return self.list(request, *args, **kwargs)

    def post(self, request, pk=None, *args, **kwargs):
        if pk:
            return Response({"Method 'POST' not allowed on detail page"}, status=status.HTTP_405_METHOD_NOT_ALLOWED)
        return self.create(request, *args, **kwargs)

    def put(self, request, pk=None, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    def patch(self, request, pk=None, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)
    

class ProductDetailView(RetrieveModelMixin, UpdateModelMixin, DestroyModelMixin, GenericAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)
    
class ReviewView(ListModelMixin,
                    CreateModelMixin,
                    DestroyModelMixin,
                    RetrieveModelMixin,
                    GenericAPIView):
    
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticated]


    def get(self, request, pk=None, *args, **kwargs):
        if pk:
            return self.retrieve(request, *args, **kwargs)
        return self.list(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)

class ReviewListView(ListModelMixin, GenericAPIView):
    serializer_class = ReviewSerializer

    def get_queryset(self):
        product_pk = self.kwargs.get('product_pk')
        return Review.objects.filter(product_id=product_pk)

    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)
    
    
class ReviewDetailView(RetrieveModelMixin, UpdateModelMixin, DestroyModelMixin, GenericAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer

    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)
    
class Tagview(ListModelMixin, DestroyModelMixin, CreateModelMixin, GenericAPIView):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer
    
    def get(self, request, pk=None, *args, **kwargs):
        return self.list(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)
    
class CategoryView(ListModelMixin, CreateModelMixin, GenericAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    
    def get(self, request, pk=None, *args, **kwargs):
        return self.list(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)
