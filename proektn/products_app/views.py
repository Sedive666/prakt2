from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, DeleteView, UpdateView
from django.urls import reverse_lazy
from .models import *
from .forms import *


def info_view(request):
    return render(request, "info.html")

def home_view(request):
    return render(request, "home.html")

def about_view(request):
    return render(request, "about.html")

def contacts_view(request):
    return render(request, "contacts.html")

def how_to_find_view(request):
    return render(request, "how_to_find.html")

def categories_view(request):
    return render(request, "categories.html")

def cart_view(request):
    return render(request, "cart.html")

def manage_view(request):
    return render(request, "manage.html")


class SneakersListView(ListView):
    model = Sneakers
    template_name = 'sneakers/sneakers_list.html'
    context_object_name = 'sneakers_list'

class SneakersDetailView(DetailView):
    model = Sneakers
    template_name = 'sneakers/sneakers_detail.html'
    context_object_name = 'sneakers'

class SneakersCreateView(CreateView):
    model = Sneakers
    form_class = SneakersForm
    template_name = 'sneakers/sneakers_form.html'
    success_url = reverse_lazy('sneakers_list')

class SneakersUpdateView(UpdateView):
    model = Sneakers
    form_class = SneakersForm
    template_name = 'sneakers/sneakers_form.html'
    success_url = reverse_lazy('sneakers_list')

class SneakersDeleteView(DeleteView):
    model = Sneakers
    template_name = 'sneakers/sneakers_confirm_delete.html'
    success_url = reverse_lazy('sneakers_list')


class CategoryListView(ListView):
    model = Category
    template_name = 'category/category_list.html'
    context_object_name = 'category_list'

class CategoryDetailView(DetailView):
    model = Category
    template_name = 'category/category_detail.html'
    context_object_name = 'category'

class CategoryCreateView(CreateView):
    model = Category
    form_class = CategoryForm
    template_name = 'category/category_form.html'
    success_url = reverse_lazy('category_list')

class CategoryUpdateView(UpdateView):
    model = Category
    form_class = CategoryForm
    template_name = 'category/category_form.html'
    success_url = reverse_lazy('category_list')

class CategoryDeleteView(DeleteView):
    model = Category
    template_name = 'category/category_confirm_delete.html'
    success_url = reverse_lazy('category_list')


class BrandListView(ListView):
    model = Brand
    template_name = 'brand/brand_list.html'
    context_object_name = 'brand_list'

class BrandDetailView(DetailView):
    model = Brand
    template_name = 'brand/brand_detail.html'
    context_object_name = 'brand'

class BrandCreateView(CreateView):
    model = Brand
    form_class = BrandForm
    template_name = 'brand/brand_form.html'
    success_url = reverse_lazy('brand_list')

class BrandUpdateView(UpdateView):
    model = Brand
    form_class = BrandForm
    template_name = 'brand/brand_form.html'
    success_url = reverse_lazy('brand_list')

class BrandDeleteView(DeleteView):
    model = Brand
    template_name = 'brand/brand_confirm_delete.html'
    success_url = reverse_lazy('brand_list')


class CollectionListView(ListView):
    model = Collection
    template_name = 'collection/collection_list.html'
    context_object_name = 'collection_list'

class CollectionDetailView(DetailView):
    model = Collection
    template_name = 'collection/collection_detail.html'
    context_object_name = 'collection'

class CollectionCreateView(CreateView):
    model = Collection
    form_class = CollectionForm
    template_name = 'collection/collection_form.html'
    success_url = reverse_lazy('collection_list')

class CollectionUpdateView(UpdateView):
    model = Collection
    form_class = CollectionForm
    template_name = 'collection/collection_form.html'
    success_url = reverse_lazy('collection_list')

class CollectionDeleteView(DeleteView):
    model = Collection
    template_name = 'collection/collection_confirm_delete.html'
    success_url = reverse_lazy('collection_list')


class SizeListView(ListView):
    model = Size
    template_name = 'size/size_list.html'
    context_object_name = 'size_list'

class SizeDetailView(DetailView):
    model = Size
    template_name = 'size/size_detail.html'
    context_object_name = 'size'

class SizeCreateView(CreateView):
    model = Size
    form_class = SizeForm
    template_name = 'size/size_form.html'
    success_url = reverse_lazy('size_list')

class SizeUpdateView(UpdateView):
    model = Size
    form_class = SizeForm
    template_name = 'size/size_form.html'
    success_url = reverse_lazy('size_list')

class SizeDeleteView(DeleteView):
    model = Size
    template_name = 'size/size_confirm_delete.html'
    success_url = reverse_lazy('size_list')
