from rest_framework import filters, viewsets, permissions, generics
from .models import Categoria, Tecnologia, Proyecto
from .serializers import CategoriaSerializer, TecnologiaSerializer, ProyectoSerializer, RegistroSerializer, UsuarioSerializer
from .pagination import PaginacionEstandar

class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.order_by("nombre")
    serializer_class = CategoriaSerializer
    pagination_class = PaginacionEstandar
    filter_backends = [
        filters.SearchFilter,
        filters.OrderingFilter
    ]
    search_fields = ['nombre']
    ordering_fields = ['nombre', 'id']
    ordering = ['nombre']


class TecnologiaViewSet(viewsets.ModelViewSet):
    queryset = Tecnologia.objects.order_by("nombre")
    serializer_class = TecnologiaSerializer

class ProyectoViewSet(viewsets.ModelViewSet):
    queryset = Proyecto.objects.order_by("titulo")
    serializer_class = ProyectoSerializer


class RegistroView(generics.CreateAPIView):
    serializer_class = RegistroSerializer
    permission_classes = [permissions.AllowAny]

class PerfilView(generics.RetrieveAPIView):
    serializer_class = UsuarioSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user