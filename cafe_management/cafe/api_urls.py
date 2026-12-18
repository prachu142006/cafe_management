from django.urls import path

from .api_views import (
    CategoryListCreateAPI,
    CategoryDetailAPI,
    CafeItemListCreateAPI,
    CafeItemDetailAPI
)


urlpatterns = [

    # Category API

    path(
        'categories/',
        CategoryListCreateAPI.as_view(),
        name='api_category_list'
    ),

    path(
        'categories/<int:pk>/',
        CategoryDetailAPI.as_view(),
        name='api_category_detail'
    ),


    # Cafe Item API

    path(
        'items/',
        CafeItemListCreateAPI.as_view(),
        name='api_item_list'
    ),

    path(
        'items/<int:pk>/',
        CafeItemDetailAPI.as_view(),
        name='api_item_detail'
    ),

]