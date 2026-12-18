from rest_framework import serializers
from .models import Category, CafeItem


class CategorySerializer(serializers.ModelSerializer):

    class Meta:

        model = Category

        fields = [
            'id',
            'category_name'
        ]

        read_only_fields = ['id']


class CafeItemSerializer(serializers.ModelSerializer):

    class Meta:

        model = CafeItem

        fields = [
            'id',
            'item_name',
            'price',
            'category'
        ]

        read_only_fields = ['id']