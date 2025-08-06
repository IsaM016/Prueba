from django.urls import path
from .views import IndexView, ListarProductosView

app_name = 'MVC'

urlpatterns = [
    path('', IndexView.as_view(), name='index'),
    path('/lista-productos', ListarProductosView.as_view(), name='lista_productos'),
]