from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView, RedirectView
from .models import Post, Tag, Category, Reaction
from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .forms import CreatePostForm
from django.urls import reverse_lazy, reverse
import sweetify
import json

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
        tags = list(Tag.objects.all().values_list('name', flat=True))
        context['tags'] = json.dumps(tags)

        return context
    
    def form_valid(self, form):

        new_post = form.save()

        tags_json = self.request.POST.get("tags", "[]")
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
        tags = list(Tag.objects.all().values_list('name', flat=True))
        context['tags'] = json.dumps(tags)
        tags_selected = list(self.object.tags.all().values_list('name', flat=True))
        context['selected_tags'] = json.dumps(tags_selected)

        return context

    def form_valid(self, form):

        update_post = form.save()

        tags_selected = self.request.POST.get("tags", "[]")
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
        context['categories'] = Category.objects.all().values_list('name', flat=True)
        context['tags'] = Tag.objects.all().values_list('name', flat=True)

        return context

    def get_queryset(self):
        queryset = Post.objects.filter(published=True).order_by("-created_at")
        search = self.request.GET.get("search")
        category = self.request.GET.get("category")

        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) |
                Q(content__icontains=search)
            )
        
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
        if self.request.user:
            post = kwargs.get("object")
            context["liked"] = Reaction.objects.filter(user=self.request.user.id, post=post.id_post).exists()
        return context

@login_required
def like_post_view(request, pk:int):

    if request.method == "POST":
        post = get_object_or_404(Post, id_post=pk)
        reaction_find = Reaction.objects.filter(user=request.user.id, post=post.id_post).first()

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

        return HttpResponseRedirect(reverse("post_detail", args=[post.slug]))