from django.contrib import admin
from django.urls import path, include  # <-- Убедитесь, что 'include' импортирован

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # ДОБАВЬТЕ ЭТУ СТРОЧКУ
    # Она говорит Django: "Все URL, которые начинаются с '', 
    # ищи в файле 'route/urls.py'"
    path('', include('route.urls')), 
]