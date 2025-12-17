from rest_framework.serializers import *
from .models import *


class CatalogSerializer(ModelSerializer):
    class Meta:
        model = Catalog
        fields = ['id','name','name','subcategory']

class SubCategorySerializer(ModelSerializer):
    catalogs = CatalogSerializer
    class Meta:
        model = SubCategory
        fields = ['id','name','category']

class CategorySerializer(ModelSerializer):
    subcategories = SubCategorySerializer
    class Meta:
        model = Category
        fields = ['id','title']