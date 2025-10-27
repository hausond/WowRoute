from django.urls import path
from . import views

app_name = 'route'

urlpatterns = [
    # Главная страница
    path('', views.index, name='index'),

    # Страница со списком специализаций для класса (бывшая страница гайда)
    path('class/<slug:class_slug>/', views.class_detail_view, name='class_detail'),

    # НОВЫЙ URL: страница с гайдом для конкретной специализации
    path('class/<slug:class_slug>/<slug:spec_slug>/', views.spec_guide_view, name='spec_guide'),

    # Аутентификация и личный кабинет
    path('account/register/', views.register_view, name='register'),
    path('account/login/', views.login_view, name='login'),
    path('account/logout/', views.logout_view, name='logout'),
    path('account/profile/', views.profile_view, name='profile'),
]
