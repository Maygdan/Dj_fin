from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import (ListView, DetailView, CreateView, UpdateView, DeleteView)
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Q
from .forms import SearchForm, PostForm, ResponseForm  # Предполагаю, ResponseForm существует
from django.urls import reverse_lazy
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .models import Post, Category, Response

class AddResponse(LoginRequiredMixin, CreateView):
    model = Response
    form_class = ResponseForm
    template_name = 'respons/add_response.html'
    pk_url_kwarg = 'id'
    context_object_name = 'response'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['post'] = get_object_or_404(Post, id=self.kwargs['id'])
        return context

    def form_valid(self, form):
        post = get_object_or_404(Post, id=self.kwargs['id'])

        # Проверка: нельзя откликнуться на свой пост
        if post.author == self.request.user:
            messages.error(self.request, 'Вы не можете откликнуться на свой пост.')
            return redirect('detail', id=post.id)
        
        # Проверка: дубликат отклика (благодаря unique_together, но добавим сообщение)
        if Response.objects.filter(post=post, user=self.request.user).exists():
            messages.warning(self.request, 'Вы уже откликнулись на этот пост.')
            return redirect('detail', id=post.id)
        
        # Сохранение отклика
        response = form.save(commit=False)
        response.post = post
        response.user = self.request.user
        response.save()
        
        # Email автору поста
        author_email = post.author.email # type: ignore
        send_mail(
            'Новый отклик на ваш пост',
            f'Пользователь {self.request.user.username} откликнулся на "{post.title}":\n{response.text[:100]}...',
            settings.DEFAULT_FROM_EMAIL,
            [author_email],
            fail_silently=False,
        )
        
        # Email откликнувшемуся пользователю
        user_email = self.request.user.email # type: ignore
        if user_email:
            send_mail(
                'Вы подали отклик на пост',
                f'Вы успешно откликнулись на пост "{post.title}". Ожидайте ответа от автора.',
                settings.DEFAULT_FROM_EMAIL,
                [user_email],
                fail_silently=False,
            )
        
        messages.success(self.request, 'Отклик добавлен!')
        return redirect('detail', id=post.id)

    def get_success_url(self):
        return reverse_lazy('detail', kwargs={'id': self.kwargs['id']})

class PostList(ListView):
    model = Post
    template_name = 'posts/posts_list.html' 
    context_object_name = 'posts'
    paginate_by = 10
    ordering = ['-date']

    def get_queryset(self):
        queryset = super().get_queryset()
        form = SearchForm(self.request.GET)
        if form.is_valid():
            query = form.cleaned_data.get('query')
            if query:
                if query.startswith('#'):
                    category_name = query[1:]  
                    queryset = queryset.filter(category__name__icontains=category_name)
                else:
                    queryset = queryset.filter(
                        Q(title__icontains=query) | Q(text__icontains=query)
                    )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = SearchForm(self.request.GET)
        return context

class PostDetail(DetailView):
    model = Post
    template_name = 'posts/post_detail.html'
    context_object_name = 'post'
    pk_url_kwarg = 'id'  

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['responses'] = self.object.responses.all() # type: ignore
        context['response_form'] = ResponseForm()
        context['can_respond'] = self.object.author != self.request.user # type: ignore
        return context

# ... (остальные views: PostCreate, PostDelete, PostUpdate остаются без изменений)

class MyResponsesList(LoginRequiredMixin, ListView):
    model = Response
    template_name = 'respons/my_responses.html'
    context_object_name = 'responses'
    paginate_by = 10

    def get_queryset(self):
        return Response.objects.filter(user=self.request.user).order_by('-created_at')

# НОВАЯ: Список откликов на посты автора
class MyPostResponsesList(LoginRequiredMixin, ListView):
    model = Response
    template_name = 'respons/my_post_responses.html'
    context_object_name = 'responses'
    paginate_by = 10

    def get_queryset(self):
        queryset = Response.objects.filter(post__author=self.request.user).order_by('-created_at')
        
        post_query = self.request.GET.get('post_query')
        if post_query:
            queryset = queryset.filter(post__title__icontains=post_query)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['my_posts'] = Post.objects.filter(author=self.request.user).values('id', 'title')
        context['post_query'] = self.request.GET.get('post_query', '')
        return context

# НОВАЯ: Принятие отклика
class AcceptResponse(LoginRequiredMixin, UpdateView):
    model = Response
    fields = []
    template_name = 'respons/accept_response.html'  # Опционально для confirm
    pk_url_kwarg = 'response_id'
    success_url = reverse_lazy('my_post_responses')

    def get_queryset(self):
        return Response.objects.filter(post__author=self.request.user)

    def form_valid(self, form):
        response = self.object # type: ignore
        response.accepted = True
        response.save()
        
        user_email = response.user.email
        if user_email:
            send_mail(
                'Ваш отклик принят!',
                f'Автор поста "{response.post.title}" принял ваш отклик. Свяжитесь для деталей.',
                settings.DEFAULT_FROM_EMAIL,
                [user_email],
                fail_silently=False,
            )
        
        messages.success(self.request, f'Отклик от {response.user.username} принят!')
        return super().form_valid(form)

# НОВАЯ: Удаление отклика
class DeleteResponse(LoginRequiredMixin, DeleteView):
    model = Response
    template_name = 'respons/delete_response.html'
    context_object_name = 'response'
    pk_url_kwarg = 'response_id'
    success_url = reverse_lazy('my_post_responses')

    def get_queryset(self):
        return Response.objects.filter(post__author=self.request.user)

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Отклик удалён.')
        return super().delete(request, *args, **kwargs)

class PostCreate(LoginRequiredMixin, CreateView):  
    model = Post
    form_class = PostForm
    template_name = 'posts/post_create.html'
    context_object_name = 'create'
    success_url = reverse_lazy('list')  

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

class PostDelete(LoginRequiredMixin, DeleteView):  
    model = Post
    template_name = 'posts/post_delete.html'
    context_object_name = 'del'
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('list')  
    permission_required = 'posts.delete_post' 

class PostUpdate(LoginRequiredMixin, UpdateView): 
    model = Post
    form_class = PostForm
    template_name = 'posts/post_edit.html'
    context_object_name = 'edit'
    pk_url_kwarg = 'id'