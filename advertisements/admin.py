from django.contrib import admin
from advertisements.models import Advertisement


@admin.register(Advertisement)
class AdvertisementAdmin(admin.ModelAdmin):
    """Настройка отображения модели Advertisement в админке."""

    # Поля, которые будут отображаться в списке
    list_display = ('id', 'title', 'status', 'creator', 'created_at', 'updated_at')

    # Фильтры в правой колонке
    list_filter = ('status', 'created_at', 'creator')

    # Поля для поиска
    search_fields = ('title', 'description', 'creator__username')

    # Поля, которые нельзя редактировать (автоматические)
    readonly_fields = ('created_at', 'updated_at')