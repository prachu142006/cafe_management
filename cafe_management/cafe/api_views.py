from rest_framework import generics

from .models import Category, CafeItem

from .serializers import (
    CategorySerializer,
    CafeItemSerializer
)


# GET: Display all categories
# POST: Create new category

class CategoryListCreateAPI(generics.ListCreateAPIView):

    queryset = Category.objects.all().order_by('id')

    serializer_class = CategorySerializer


# GET: Display single category
# PUT: Update complete category
# PATCH: Update partial category
# DELETE: Delete category

class CategoryDetailAPI(
    generics.RetrieveUpdateDestroyAPIView
):

    queryset = Category.objects.all()

    serializer_class = CategorySerializer


# GET: Display all cafe items
# POST: Create new cafe item

class CafeItemListCreateAPI(generics.ListCreateAPIView):

    queryset = CafeItem.objects.all().order_by('id')

    serializer_class = CafeItemSerializer


# GET: Display single cafe item
# PUT: Update complete cafe item
# PATCH: Update partial cafe item
# DELETE: Delete cafe item

class CafeItemDetailAPI(
    generics.RetrieveUpdateDestroyAPIView
):

    queryset = CafeItem.objects.all()

    serializer_class = CafeItemSerializer