from django.db import models
from django.urls import reverse

class WoWClass(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название класса")
    slug = models.SlugField(max_length=100, unique=True, verbose_name="URL slug")
    image = models.CharField(max_length=200, verbose_name="Путь к изображению")
    border_color = models.CharField(max_length=20, verbose_name="Цвет рамки (HEX или CSS)")

    def __str__(self):
        return self.name
    
    # Эта ссылка теперь будет вести на страницу выбора специализации
    def get_absolute_url(self):
        return reverse('route:class_detail', kwargs={'class_slug': self.slug})

    class Meta:
        verbose_name = "Класс WoW"
        verbose_name_plural = "Классы WoW"
        ordering = ['name']


# НОВАЯ МОДЕЛЬ
class Specialization(models.Model):
    wow_class = models.ForeignKey(WoWClass, on_delete=models.CASCADE, related_name='specializations', verbose_name="Класс")
    name = models.CharField(max_length=100, verbose_name="Название специализации")
    slug = models.SlugField(max_length=100, unique=True, verbose_name="URL slug")
    icon = models.CharField(max_length=100, default="🛡️", verbose_name="Иконка роли (эмодзи)") # 🛡️ Танк, ❤️ Лекарь, ⚔️ Боец

    def __str__(self):
        return f"{self.wow_class.name} - {self.name}"

    # Эта ссылка будет вести на страницу КОНКРЕТНОГО гайда
    def get_absolute_url(self):
        return reverse('route:spec_guide', kwargs={'class_slug': self.wow_class.slug, 'spec_slug': self.slug})

    class Meta:
        verbose_name = "Специализация"
        verbose_name_plural = "Специализации"
        ordering = ['name']