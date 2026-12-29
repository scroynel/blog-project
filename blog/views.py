from django.shortcuts import redirect, render, get_object_or_404
from .models import Post, Tag, Comment
from django.db.models import Count
from .services.tag_generator import generate_tags
from django.views import View
from .forms import PostForm
import logging

from django.http import JsonResponse


logger = logging.getLogger(__name__)


class MainView(View):
    def get_context(self, request):
        create_post_form = PostForm()
        posts = Post.objects.filter(author=request.user).select_related('author').prefetch_related('tags', 'likes', 'reposts', 'comments', 'comments__likes').annotate(likes_count=Count('likes', distinct=True), reposts_count=Count('reposts', distinct=True), comments_count=Count('comments', distinct=True)).order_by('-created_at')
        context = {
            'posts': posts,
            'posts_count': posts.count(), 
            'user_following': request.user.following.count(),
            'user_followers': request.user.followers.count(),
            'create_post_form': create_post_form
        }
        
        return context


    def get(self, request):
        context = self.get_context(request)
        return render(request, 'blog/main.html', context)


    def post(self, request):
        # content = request.POST.get('content').strip()
        if 'create_post' in request.POST:
            form = PostForm(request.POST)
            if form.is_valid():
                post = form.save(commit=False)
                post.author = request.user
                post.save()

                try:
                    gen_tags = generate_tags(post.content)
                    if gen_tags:
                        tags = [Tag.objects.get_or_create(name=name)[0] for name in gen_tags]
                        post.tags.add(*tags)
                    post.tags_generated = True
                    post.save(update_fields=['tags_generated'])
                except Exception:
                    logger.exception(
                        "Failed to regenerate tags for post %s",
                        post.pk
                    )
                return redirect('main')

            context = self.get_context(request)
            context['create_post_form'] = form

            return render(request, 'blog/main.html', context)
        return redirect('main')
      

class CreateCommentView(View):
    def post(self, request, post_id):
        post = get_object_or_404(Post, pk=post_id)
        content = request.POST.get('content').strip()
        parent_id = request.POST.get('parent_id')
        if content:
            parent = None

            if parent_id:
                parent = get_object_or_404(Comment, pk=parent_id, post=post)

            Comment.objects.create(
                post = post,
                author = request.user,
                content = content,
                parent = parent
            )
            return redirect('main')


class DeletePostView(View):
    def post(self, request, post_id):
        post = get_object_or_404(Post, pk=post_id)
        print(f'Post {post.pk} deleted by user {request.user.pk} with description: {post.content}')
        post.delete()
        return redirect('main')


class TogglePostLikeView(View):
    def post(self, request, post_id):
        post = get_object_or_404(Post, pk=post_id)

        if post.likes.filter(pk=request.user.pk).exists():
            post.likes.remove(request.user)
            is_liked = False
        else:
            post.likes.add(request.user)
            is_liked = True

        return JsonResponse({
            'is_liked': is_liked,
            'likes_count': post.likes.count()
        })


class ToggleCommentLikeView(View):
    def post(self, request, comment_id):
        comment = get_object_or_404(Comment, pk=comment_id)
        
        if comment.likes.filter(pk=request.user.pk).exists():
            comment.likes.remove(request.user)
            is_liked = False
        else:
            comment.likes.add(request.user)
            is_liked = True

        return JsonResponse({
            'is_liked': is_liked,
            'likes_count': comment.likes.count()
        })