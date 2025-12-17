from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *

router = DefaultRouter()
router.register("categories", CategoryViewSet, basename="category")
router.register("subcategories", SubCategoryViewSet, basename="subcategory")
router.register("catalogs", CatalogViewSet, basename="catalog")

urlpatterns = [
    path("", include(router.urls))
]