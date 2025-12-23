from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.http import HttpResponseRedirect
from .models import Category, Tag
from django.urls import reverse_lazy
from .forms import CreateCategoryForm, CreateTagForm
import sweetify
from apps.roles.mixin import PermissionAccessMixin, AdminPanelAccessMixin

class ListTagsView(AdminPanelAccessMixin, PermissionAccessMixin, ListView):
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

class CreateTagView(AdminPanelAccessMixin, PermissionAccessMixin, CreateView):
    model = Tag
    template_name = "tags/create_tag.html"
    form_class = CreateTagForm
    success_url = reverse_lazy("list_tags")
    permission_codename = ("add_tag",)

    def form_valid(self, form):
        sweetify.success(self.request, title="Etiqueta Creada", text="La etiqueta fue creada con exito!", persistent="Cerrar")
        return super().form_valid(form)
    
class UpdateTagView(AdminPanelAccessMixin, PermissionAccessMixin, UpdateView):
    model = Tag
    template_name = "tags/update_tag.html"
    form_class = CreateTagForm
    success_url = reverse_lazy("list_tags")
    permission_codename = ("change_tag",)

    def form_valid(self, form):
        sweetify.success(self.request, title="Etiqueta Actualizada", text="La etiqueta fue actualizada con exito!", persistent="Cerrar")
        return super().form_valid(form)

class DeleteTagView(AdminPanelAccessMixin, PermissionAccessMixin, DeleteView):
    model = Tag
    success_url = reverse_lazy("list_tags")
    permission_codename = ("delete_tag",)

    def post(self, request, *args, **kwargs):

        tag = self.get_object()
        tag.posts.clear()
        tag.delete()

        sweetify.success(self.request, title="Etiqueta Eliminada", text="La etiqueta fue eliminada con exito!", persistent="Cerrar")
        return HttpResponseRedirect(self.success_url)

class ListCategoriesView(AdminPanelAccessMixin, PermissionAccessMixin, ListView):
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

class CreateCategoryView(AdminPanelAccessMixin, PermissionAccessMixin, CreateView):

    model = Category
    template_name = "categories/create_category.html"
    form_class = CreateCategoryForm
    success_url = reverse_lazy("list_categories")
    permission_codename = ("add_category",)

    def form_valid(self, form):
        sweetify.success(self.request, title="Categoria Creada", text="La categoria fue creada con exito!", persistent="Cerrar")
        return super().form_valid(form)

class UpdateCategoryView(AdminPanelAccessMixin, PermissionAccessMixin, UpdateView):

    model = Category
    template_name = "categories/update_category.html"
    form_class = CreateCategoryForm
    success_url = reverse_lazy("list_categories")
    permission_codename = ("change_category",)

    def form_valid(self, form):
        sweetify.success(self.request, title="Categoria Actualizada", text="La categoria se actualizo correctamente", persistent="Cerrar")
        return super().form_valid(form)

class DeleteCategoryView(AdminPanelAccessMixin, PermissionAccessMixin, DeleteView):
    model = Category
    success_url = reverse_lazy("list_categories")
    permission_codename = ("delete_category",)

    def post(self, request, *args, **kwargs):

        category = self.get_object()
        posts = category.posts.all()

        if posts.count() != 0:
            for post in posts:
                post.category = None
        
        category.delete()
        sweetify.success(self.request, title="Categoria Eliminada", text="La categoria se elimino con exito!", persistent="Cerrar")
        return HttpResponseRedirect(self.success_url)