from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from .models import Post, Tag, Category, Reaction, PostViews
from django.db.models import Model
from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .forms import CreatePostForm, CreateCommentForm, CreateCategoryForm, CreateTagForm
from django.urls import reverse_lazy, reverse
import sweetify
import json

def get_all_value_list(model: Model):
    return model.objects.all().values_list('name', flat=True)

def get_all_reactions(id_user:int, id_post:int):
    return Reaction.objects.filter(user=id_user, post=id_post)

class ListTagsView(ListView):
    model = Tag
    template_name = "tags/list_tags.html"
    context_object_name = "list_tags"
    queryset = Tag.objects.all().order_by("name")
    paginate_by = 10

    def get_queryset(self):
        queryset = self.queryset
        search = self.request.GET.get("search")

        if search:
            queryset = queryset.filter(name__icontains=search)

        return queryset

class CreateTagView(CreateView):
    model = Tag
    template_name = "tags/create_tag.html"
    form_class = CreateTagForm
    success_url = reverse_lazy("list_tags")

    def form_valid(self, form):
        sweetify.success(self.request, 'Etiqueta creada con exito!', persistent='Cerrar')
        return super().form_valid(form)
    
class UpdateTagView(UpdateView):
    model = Tag
    template_name = "tags/update_tag.html"
    form_class = CreateTagForm
    success_url = reverse_lazy("list_tags")

    def form_valid(self, form):
        sweetify.success(self.request, 'Etiqueta actualizada con exito!', persistent='Cerrar')
        return super().form_valid(form)

class ListCategoriesView(ListView):
    model = Category
    template_name = "categories/list_categories.html"
    context_object_name = "list_categories"
    queryset = Category.objects.all().order_by("name")
    paginate_by = 10

    def get_queryset(self):
        queryset = self.queryset
        search = self.request.GET.get("search")

        if search:
            queryset = queryset.filter(name__icontains=search)

        return queryset

class CreateCategoryView(CreateView):

    model = Category
    template_name = "categories/create_category.html"
    form_class = CreateCategoryForm
    success_url = reverse_lazy("list_categories")

    def form_valid(self, form):
        sweetify.success(self.request, 'Categoria creada con exito!', persistent='Cerrar')
        return super().form_valid(form)

class UpdateCategoryView(UpdateView):

    model = Category
    template_name = "categories/update_category.html"
    form_class = CreateCategoryForm
    success_url = reverse_lazy("list_categories")

    def form_valid(self, form):
        sweetify.success(self.request, 'Categoria actualizada con exito!', persistent='Cerrar')
        return super().form_valid(form)

class ListPostsView(ListView):
    model = Post
    template_name = "posts/posts_list.html"
    context_object_name = "list_posts"
    paginate_by = 10

    def get_queryset(self):
        queryset = Post.objects.all().order_by("-created_at")
        search = self.request.GET.get("search")

        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) |
                Q(subtitle__icontains=search)
            )

        return queryset
    
class CreatePostView(CreateView):
    model = Post
    form_class = CreatePostForm
    template_name = "posts/create_post.html"
    success_url = reverse_lazy("list_posts")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        tags = list(get_all_value_list(Tag))

        context.update({
            'tags': json.dumps(tags)
        })

        return context
    
    def form_valid(self, form):

        new_post = form.save()

        tags_json = self.request.POST.get("tags", "[]")
        if tags_json:
            tags_list = json.loads(tags_json)

            for tag_name in tags_list:
                tag = Tag.objects.filter(name=tag_name).first()
                if tag:
                    new_post.tags.add(tag)

        sweetify.success(self.request, 'Publicación creada con exito!', persistent='Cerrar')
        return HttpResponseRedirect(self.success_url)
    

class UpdatePostView(UpdateView):

    model = Post
    form_class = CreatePostForm
    template_name = "posts/update_post.html"
    success_url = reverse_lazy("list_posts")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        tags = list(get_all_value_list(Tag))
        tags_selected = list(self.object.tags.all().values_list('name', flat=True))

        context.update({
            'tags': json.dumps(tags),
            'selected_tags': json.dumps(tags_selected)
        })

        return context

    def form_valid(self, form):

        update_post = form.save()
        tags_selected = self.request.POST.get("tags", "[]")

        if tags_selected:
            tags_list = json.loads(tags_selected)
            update_post.tags.clear()

            for tag_name in tags_list:
                tag = Tag.objects.filter(name=tag_name).first()
                if tag:
                    update_post.tags.add(tag)

        sweetify.success(self.request, 'Publicación actualizada con exito!', persistent='Cerrar')
        return HttpResponseRedirect(self.success_url)
    
class DeletePostView(DeleteView):

    model = Post
    template_name = "posts/confirm_delete_post.html"
    success_url = reverse_lazy("list_posts")

    def post(self, request, pk:int):

        self.get_object().soft_delete()
        sweetify.success(request, 'Publicación eliminada con exito!', persistent='Cerrar')
        return HttpResponseRedirect(self.success_url)
    
class ListPostsPublicView(ListView):
    model = Post
    template_name = "pages/posts.html"
    context_object_name = "list_posts"
    paginate_by = 20

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update({
            'categories': get_all_value_list(Category),
            'tags': get_all_value_list(Tag)
        })

        return context

    def get_queryset(self):
        queryset = Post.objects.filter(published=True)
        search = self.request.GET.get("search")
        sort = self.request.GET.get("sort")
        category = self.request.GET.get("category")

        if search:
            queryset = queryset.filter(title__icontains=search)
        
        if sort and sort == "new":
            queryset = queryset.order_by("-created_at")
        
        if sort and sort == "top":
            queryset = queryset.order_by("-views_count")

        if category:
            queryset = queryset.filter(category__name__iexact=category)

        return queryset
    
class DetailPostPublicView(DetailView):

    model = Post
    template_name = "pages/post_detail.html"
    context_object_name = "post"
    slug_field = "slug"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        post = kwargs.get("object")
        context.update({
            'form': CreateCommentForm,
            'comments': post.comments.all()
        })
        if self.request.user:
            context.update({
                'liked': get_all_reactions(self.request.user.id, post.id_post).exists()
            })

        return context
    
    def get(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            post = self.get_object()
            post_find, created_is = PostViews.objects.get_or_create(user=request.user, post=post)
            if created_is:
                post.views_count += 1
                post.save()
            
        return super().get(request, *args, **kwargs)

    @method_decorator(login_required)
    def post(self, request, *args, **kwargs):

        form = CreateCommentForm(request.POST)

        if form.is_valid():
            comment = form.save(commit=False)
            post = self.get_object()
            post.comments_count += 1
            comment.post = post
            comment.user = request.user
            comment.save()
            post.save()
            sweetify.toast(request, "Tu comentario a sido registrado con exito.", "success")

        return HttpResponseRedirect(reverse("post_detail", args=[self.get_object().slug]))

@login_required
def like_post_view(request, slug:str):

    if request.method == "POST":
        post = get_object_or_404(Post, slug=slug)
        reaction_find = get_all_reactions(request.user.id, post.id_post).first()

        if reaction_find:
            reaction_find.delete()
            post.likes -= 1
        else:
            Reaction.objects.create(
                reaction = True,
                user = request.user,
                post = post
            )
            post.likes += 1
        
        post.save()

        return HttpResponseRedirect(reverse("post_detail", args=[slug]))