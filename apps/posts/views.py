from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Post
from django.db.models import Q

class ListPostsView(ListView):
    model = Post
    template_name = "posts/posts_list.html"
    context_object_name = "list_posts"
    paginate_by = 10

    def get_queryset(self):
        queryset = Post.objects.all().order_by("-create_at")
        search = self.request.GET.get("search")

        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) |
                Q(content__icontains=search)
            )

        return queryset
