from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Post
from django.db.models import Q
from .forms import CreatePostForm
from django.urls import reverse_lazy
import sweetify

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
                Q(content__icontains=search)
            )

        return queryset
    
class CreatePostView(CreateView):
    model = Post
    form_class = CreatePostForm
    template_name = "posts/create_post.html"
    success_url = reverse_lazy("list_posts")

    def form_valid(self, form):
        sweetify.success(self.request, 'Publicación creada con exito!', persistent='Cerrar')
        return super().form_valid(form)
