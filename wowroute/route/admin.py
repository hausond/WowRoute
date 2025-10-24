from django.contrib import admin
from .models import WoWClass, Specialization

@admin.register(WoWClass)
class WoWClassAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}

# РЕГИСТРИРУЕМ НОВУЮ МОДЕЛЬ
@admin.register(Specialization)
class SpecializationAdmin(admin.ModelAdmin):
    list_display = ('name', 'wow_class', 'slug')
    list_filter = ('wow_class',) # Добавляем фильтр по классу
    prepopulated_fields = {'slug': ('name',)}