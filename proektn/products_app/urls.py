from django.urls import path
from .views import *

urlpatterns = [
    path("", home_view, name="home"),
    path("info/", info_view, name='info_view'),
    path("about/", about_view, name="about"),
    path("about/contacts/", contacts_view, name="contacts"),
    path("about/how-to-find/", how_to_find_view, name="how_to_find"),
    path("products/categories/", categories_view, name="categories"),
    path("cart/", cart_view, name="cart"),
    path("manage/", manage_view, name="manage"),

    path("sneakers/", SneakersListView.as_view(), name='sneakers_list'),
    path("sneakers/<int:pk>/", SneakersDetailView.as_view(), name='sneakers_detail'),
    path("sneakers/create/", SneakersCreateView.as_view(), name='sneakers_create'),
    path("sneakers/<int:pk>/update/", SneakersUpdateView.as_view(), name='sneakers_update'),
    path("sneakers/<int:pk>/delete/", SneakersDeleteView.as_view(), name='sneakers_delete'),

    path("categories/list/", CategoryListView.as_view(), name='category_list'),
    path("categories/<int:pk>/", CategoryDetailView.as_view(), name='category_detail'),
    path("categories/create/", CategoryCreateView.as_view(), name='category_create'),
    path("categories/<int:pk>/update/", CategoryUpdateView.as_view(), name='category_update'),
    path("categories/<int:pk>/delete/", CategoryDeleteView.as_view(), name='category_delete'),

    path("brands/", BrandListView.as_view(), name='brand_list'),
    path("brands/<int:pk>/", BrandDetailView.as_view(), name='brand_detail'),
    path("brands/create/", BrandCreateView.as_view(), name='brand_create'),
    path("brands/<int:pk>/update/", BrandUpdateView.as_view(), name='brand_update'),
    path("brands/<int:pk>/delete/", BrandDeleteView.as_view(), name='brand_delete'),

    path("collections/", CollectionListView.as_view(), name='collection_list'),
    path("collections/<int:pk>/", CollectionDetailView.as_view(), name='collection_detail'),
    path("collections/create/", CollectionCreateView.as_view(), name='collection_create'),
    path("collections/<int:pk>/update/", CollectionUpdateView.as_view(), name='collection_update'),
    path("collections/<int:pk>/delete/", CollectionDeleteView.as_view(), name='collection_delete'),

    path("sizes/", SizeListView.as_view(), name='size_list'),
    path("sizes/<int:pk>/", SizeDetailView.as_view(), name='size_detail'),
    path("sizes/create/", SizeCreateView.as_view(), name='size_create'),
    path("sizes/<int:pk>/update/", SizeUpdateView.as_view(), name='size_update'),
    path("sizes/<int:pk>/delete/", SizeDeleteView.as_view(), name='size_delete'),
]
