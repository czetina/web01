from django.contrib.auth.models import User  # <-- Importamos el modelo de usuarios de Django
from django.contrib.auth.forms import UserCreationForm  # <-- Formulario seguro para contraseñas

from django.views.generic import TemplateView  # <-- Asegúrate de importar TemplateView si no está arriba
from django import forms  # <-- Asegúrate de importar esto arriba de tu archivo
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Autor, Libro

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json


class HomeView(TemplateView):
    template_name = 'biblioteca/home.html'

# --- VISTAS PARA USUARIO INTERNO ---

class UsuarioListView(ListView):
    model = User
    template_name = 'biblioteca/usuario_list.html'
    context_object_name = 'usuarios'
    ordering = ['username']

class UsuarioCreateView(CreateView):
    model = User
    form_class = UserCreationForm  # Hace que la contraseña se oculte y encripte automáticamente
    template_name = 'biblioteca/usuario_form.html'
    success_url = reverse_lazy('usuario-list')

class UsuarioUpdateView(UpdateView):
    model = User
    # Para editar, pedimos campos básicos para no romper la encriptación de la contraseña original
    fields = ['username', 'first_name', 'last_name', 'email', 'is_staff', 'is_active']
    template_name = 'biblioteca/usuario_form.html'
    success_url = reverse_lazy('usuario-list')

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        # Cambiamos las etiquetas por defecto a español para que se vea más limpio
        form.fields['username'].label = "Nombre de usuario (Login)"
        form.fields['first_name'].label = "Nombre"
        form.fields['last_name'].label = "Apellido"
        form.fields['email'].label = "Correo Electrónico"
        form.fields['is_staff'].label = "Acceso al Admin de Django (Staff)"
        form.fields['is_active'].label = "Cuenta Activa"
        return form

class UsuarioDeleteView(DeleteView):
    model = User
    template_name = 'biblioteca/usuario_confirm_delete.html'
    success_url = reverse_lazy('usuario-list')


# --- VISTAS PARA AUTOR ---

class AutorListView(ListView):
    model = Autor
    template_name = 'autor_list.html'
    context_object_name = 'autores'
    ordering = ['apellido']  # Para orden descendente usa ['-apellido']

class AutorDetailView(DetailView):
    model = Autor
    template_name = 'biblioteca/autor_detail.html'

class AutorCreateView(CreateView):
    model = Autor
    fields = ['nombre', 'apellido', 'nacionalidad', 'fecha_nacimiento']
    template_name = 'biblioteca/autor_form.html'
    success_url = reverse_lazy('autor-list')

# CORRECCIÓN AQUÍ: Modificamos el formulario dinámicamente al construir la vista
    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields['fecha_nacimiento'].widget = forms.DateInput(
            format='%Y-%m-%d', # Formato requerido internamente por los navegadores
            attrs={'type': 'date'} # Forzar el tipo 'date' para invocar el calendario nativo
        )
        return form

class AutorUpdateView(UpdateView):
    model = Autor
    fields = ['nombre', 'apellido', 'nacionalidad', 'fecha_nacimiento']
    template_name = 'biblioteca/autor_form.html'
    success_url = reverse_lazy('autor-list')
    
 # CORRECCIÓN AQUÍ: Hacemos lo mismo para la vista de edición
    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields['fecha_nacimiento'].widget = forms.DateInput(
            format='%Y-%m-%d',
            attrs={'type': 'date'}
        )
        return form   

class AutorDeleteView(DeleteView):
    model = Autor
    template_name = 'biblioteca/autor_confirm_delete.html'
    success_url = reverse_lazy('autor-list')


# --- VISTAS PARA LIBRO ---

class LibroListView(ListView):
    model = Libro
    template_name = 'biblioteca/libro_list.html'
    context_object_name = 'libros'

class LibroDetailView(DetailView):
    model = Libro
    template_name = 'biblioteca/libro_detail.html'

class LibroCreateView(CreateView):
    model = Libro
    fields = ['titulo', 'isbn', 'fecha_publicacion', 'autor', 'resumen', 'paginas']
    template_name = 'biblioteca/libro_form.html'
    success_url = reverse_lazy('libro-list')

# Aplicamos la misma corrección para el campo del Libro
    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields['fecha_publicacion'].widget = forms.DateInput(
            format='%Y-%m-%d',
            attrs={'type': 'date'}
        )
        return form

class LibroUpdateView(UpdateView):
    model = Libro
    fields = ['titulo', 'isbn', 'fecha_publicacion', 'autor', 'resumen', 'paginas']
    template_name = 'biblioteca/libro_form.html'
    success_url = reverse_lazy('libro-list')

# Aplicamos la misma corrección para la edición del Libro
    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields['fecha_publicacion'].widget = forms.DateInput(
            format='%Y-%m-%d',
            attrs={'type': 'date'}
        )
        return form

class LibroDeleteView(DeleteView):
    model = Libro
    template_name = 'biblioteca/libro_confirm_delete.html'
    success_url = reverse_lazy('libro-list')
    
    
# Vista rápida para recibir datos mediante JavaScript (Fetch API)
@csrf_exempt
def crear_autor_ajax(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            nuevo_autor = Autor.objects.create(
                nombre=data.get('nombre'),
                apellido=data.get('apellido'),
                nacionalidad=data.get('nacionalidad', ''),
                fecha_nacimiento=data.get('fecha_nacimiento') or None
            )
            # Devolvemos el ID y la representación en texto para el select
            return JsonResponse({
                'id': nuevo_autor.id,
                'text': f"{nuevo_autor.apellido}, {nuevo_autor.nombre}"
            }, status=201)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    return JsonResponse({'error': 'Método no permitido'}, status=405)