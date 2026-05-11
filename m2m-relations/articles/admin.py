from django.contrib import admin
from django.core.exceptions import ValidationError
from django.forms import BaseInlineFormSet

from .models import Article, Tag, Scope


class ScopeInlineFormset(BaseInlineFormSet):
    """Проверка: ровно один основной раздел у статьи"""

    def clean(self):
        main_count = 0

        for form in self.forms:
            # Пропускаем формы, которые помечены на удаление
            if form.cleaned_data and form.cleaned_data.get('DELETE'):
                continue

            # Считаем только заполненные и валидные формы
            if form.cleaned_data and form.cleaned_data.get('is_main'):
                main_count += 1

        if main_count == 0:
            raise ValidationError('Укажите хотя бы один основной раздел.')
        if main_count > 1:
            raise ValidationError('Основной раздел может быть только один.')

        return super().clean()


class ScopeInline(admin.TabularInline):
    model = Scope
    formset = ScopeInlineFormset
    extra = 1
    verbose_name = 'Раздел'
    verbose_name_plural = 'Разделы'


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    inlines = [ScopeInline]
    list_display = ('title', 'published_at')
    list_filter = ('published_at',)


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)