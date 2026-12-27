from django.urls import path
from .views import MainView, CreateCommentView, TogglePostLikeView, ToggleCommentLikeView


urlpatterns = [
    path('', MainView.as_view(), name='main'),
    path('posts/<uuid:post_id>/comment/', CreateCommentView.as_view(), name='create_comment'),
    path('posts/<uuid:post_id>/like/', TogglePostLikeView.as_view(), name='toggle_post_like'),
    path('comments/<uuid:comment_id>/like/', ToggleCommentLikeView.as_view(), name='toggle_comment_like'),
]