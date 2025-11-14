# blog/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'autores', views.AutorViewSet)
router.register(r'etiquetas', views.EtiquetaViewSet)
router.register(r'articulos', views.ArticuloViewSet)

urlpatterns = [
    path('', include(router.urls)),
]