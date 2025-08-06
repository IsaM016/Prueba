from django.shortcuts import render
from django.views.generic import TemplateView


# Pagina de inicio

class IndexView(TemplateView):
    template_name = "MVC/index.html"

# listar productos view
class ListarProductosView(TemplateView):
    template_name = "MVC/lista-productos.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        products = [
            {"id": 1, "nombre": "Guayaba", "precio": 900},
            {"id": 2, "nombre": "Guayaba manzana", "precio": 2500},
            {"id": 3, "nombre": "Guayaba criolla", "precio": 300},
        ]
        context['productos'] = products

        return context







