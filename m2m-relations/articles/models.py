from django.db import models


class Tag(models.Model):
    """Тематический раздел (тег)"""
    name = models.CharField(max_length=100, verbose_name='Название раздела')

    class Meta:
        verbose_name = 'Раздел'
        verbose_name_plural = 'Разделы'
        ordering = ['name']

    def __str__(self):
        return self.name


class Scope(models.Model):
    """Промежуточная модель связи Статья ↔ Раздел"""
    article = models.ForeignKey(
        'Article',
        on_delete=models.CASCADE,
        related_name='scopes',
        verbose_name='Статья'
    )
    tag = models.ForeignKey(
        'Tag',
        on_delete=models.CASCADE,
        verbose_name='Раздел'
    )
    is_main = models.BooleanField(default=False, verbose_name='Основной раздел')

    class Meta:
        verbose_name = 'Связь статьи и раздела'
        verbose_name_plural = 'Связи статей и разделов'
        unique_together = ['article', 'tag']
        ordering = ['-is_main', 'tag__name']

    def __str__(self):
        main_mark = ' ★' if self.is_main else ''
        return f"{self.article.title} — {self.tag.name}{main_mark}"


class Article(models.Model):
    """Новостная статья"""
    title = models.CharField(max_length=256, verbose_name='Название')
    text = models.TextField(verbose_name='Текст')
    published_at = models.DateTimeField(verbose_name='Дата публикации')
    image = models.ImageField(null=True, blank=True, verbose_name='Изображение')

    # ManyToMany через промежуточную модель Scope
    tags = models.ManyToManyField(
        Tag,
        through='Scope',
        related_name='articles',
        verbose_name='Разделы'
    )

    class Meta:
        verbose_name = 'Статья'
        verbose_name_plural = 'Статьи'
        ordering = ['-published_at']

    def __str__(self):
        return self.title