from django import forms
from .models import Category, Brand, Collection, Size, Sneakers


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'description']


class BrandForm(forms.ModelForm):
    class Meta:
        model = Brand
        fields = ['name', 'country', 'description', 'logo']


class CollectionForm(forms.ModelForm):
    class Meta:
        model = Collection
        fields = ['name', 'description']


class SizeForm(forms.ModelForm):
    class Meta:
        model = Size
        fields = ['eu_size', 'us_size', 'length_cm']


class SneakersForm(forms.ModelForm):
    class Meta:
        model = Sneakers
        fields = ['name', 'description', 'price', 'size', 'color', 'photo', 'is_exists', 'category', 'brand', 'collection']
