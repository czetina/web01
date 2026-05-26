from django.urls import path
from . import views

urlpatterns = [
    # Ruta raíz para la página de inicio
    path("", views.HomeView.as_view(), name="home"),
      
    # URLs de Autores
    path("autores/", views.AutorListView.as_view(), name="autor-list"),
    path("autores/<int:pk>/", views.AutorDetailView.as_view(), name="autor-detail"),
    path("autores/nuevo/", views.AutorCreateView.as_view(), name="autor-create"),
    path("autores/<int:pk>/editar/", views.AutorUpdateView.as_view(), name="autor-update"),
    path("autores/<int:pk>/eliminar/", views.AutorDeleteView.as_view(), name="autor-delete"),
    # URLs de Libros
    path("libros/", views.LibroListView.as_view(), name="libro-list"),
    path("libros/<int:pk>/", views.LibroDetailView.as_view(), name="libro-detail"),
    path("libros/nuevo/", views.LibroCreateView.as_view(), name="libro-create"),
    path("libros/<int:pk>/editar/", views.LibroUpdateView.as_view(), name="libro-update"),
    path("libros/<int:pk>/eliminar/", views.LibroDeleteView.as_view(), name="libro-delete"),

# Ruta para la creación dinámica del autor
    path("autores/crear-rapido/", views.crear_autor_ajax, name="autor-create-ajax"), 
 
# URLs de Usuarios internos
    path("usuarios/", views.UsuarioListView.as_view(), name="usuario-list"),
    path("usuarios/nuevo/", views.UsuarioCreateView.as_view(), name="usuario-create"),
    path("usuarios/<int:pk>/editar/", views.UsuarioUpdateView.as_view(), name="usuario-update"),
    path("usuarios/<int:pk>/eliminar/", views.UsuarioDeleteView.as_view(), name="usuario-delete"), 
    
]