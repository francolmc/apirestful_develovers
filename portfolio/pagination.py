from rest_framework.pagination import PageNumberPagination

class PaginacionEstandar(PageNumberPagination):
    page_size = 5
    page_size_query_param = 'page_size' # el usuario puede definir mas registro por pagina
    max_page_size = 50