from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static  
from .views import PostList, PostDetail, PostCreate, PostDelete, PostUpdate, MyResponsesList, AddResponse, MyPostResponsesList, AcceptResponse, DeleteResponse  # Добавлены новые views

urlpatterns = [
    path('', PostList.as_view(), name='list'),
    path('<int:id>/', PostDetail.as_view(), name='detail'),  # Добавлен слеш в конце для консистентности
    path('create/', PostCreate.as_view(), name='create'),
    path('delete/<int:id>/', PostDelete.as_view(), name='del'),
    path('edit/<int:id>/', PostUpdate.as_view(), name='edit'),
    path('accounts/', include('accounts.urls', namespace='account')),
    path('post/<int:id>/response/add/', AddResponse.as_view(), name='add_response'),
    path('my-responses/', MyResponsesList.as_view(), name='my_responses'),
    # Новые пути
    path('my-post-responses/', MyPostResponsesList.as_view(), name='my_post_responses'),
    path('accept-response/<int:response_id>/', AcceptResponse.as_view(), name='accept_response'),
    path('delete-response/<int:response_id>/', DeleteResponse.as_view(), name='delete_response'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
