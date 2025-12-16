from django.views.generic import ListView, CreateView, UpdateView
from .models import Category, Tag
from django.urls import reverse_lazy
from .forms import CreateCategoryForm, CreateTagForm
import sweetify
from apps.roles.mixin import PermissionValidMixin

# Create your views here.
class ListTagsView(PermissionValidMixin, ListView):
    model = Tag
    template_name = "tags/list_tags.html"
    context_object_name = "list_tags"
    queryset = Tag.objects.all().order_by("name")
    paginate_by = 10
    permission_codename = ("view_tag",)

    def get_queryset(self):
        queryset = self.queryset
        search = self.request.GET.get("search")

        if search:
            queryset = queryset.filter(name__icontains=search)

        return queryset

class CreateTagView(PermissionValidMixin, CreateView):
    model = Tag
    template_name = "tags/create_tag.html"
    form_class = CreateTagForm
    success_url = reverse_lazy("list_tags")
    permission_codename = ("add_tag",)

    def form_valid(self, form):
        sweetify.success(self.request, 'Etiqueta creada con exito!', persistent='Cerrar')
        return super().form_valid(form)
    
class UpdateTagView(PermissionValidMixin, UpdateView):
    model = Tag
    template_name = "tags/update_tag.html"
    form_class = CreateTagForm
    success_url = reverse_lazy("list_tags")
    permission_codename = ("change_tag",)

    def form_valid(self, form):
        sweetify.success(self.request, 'Etiqueta actualizada con exito!', persistent='Cerrar')
        return super().form_valid(form)

class ListCategoriesView(PermissionValidMixin, ListView):
    model = Category
    template_name = "categories/list_categories.html"
    context_object_name = "list_categories"
    queryset = Category.objects.all().order_by("name")
    paginate_by = 10
    permission_codename = ("view_category",)

    def get_queryset(self):
        queryset = self.queryset
        search = self.request.GET.get("search")

        if search:
            queryset = queryset.filter(name__icontains=search)

        return queryset

class CreateCategoryView(PermissionValidMixin, CreateView):

    model = Category
    template_name = "categories/create_category.html"
    form_class = CreateCategoryForm
    success_url = reverse_lazy("list_categories")
    permission_codename = ("add_category",)

    def form_valid(self, form):
        sweetify.success(self.request, 'Categoria creada con exito!', persistent='Cerrar')
        return super().form_valid(form)

class UpdateCategoryView(PermissionValidMixin, UpdateView):

    model = Category
    template_name = "categories/update_category.html"
    form_class = CreateCategoryForm
    success_url = reverse_lazy("list_categories")
    permission_codename = ("change_category",)

    def form_valid(self, form):
        sweetify.success(self.request, 'Categoria actualizada con exito!', persistent='Cerrar')
        return super().form_valid(form)