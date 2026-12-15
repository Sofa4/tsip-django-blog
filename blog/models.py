from django.db import models


class Review(models.Model):
    full_name = models.CharField('ФИО', max_length=200)
    email = models.EmailField('Электронная почта')
    text = models.TextField('Текст отзыва')
    is_verified = models.BooleanField('Проверено', default=False)

    class Meta:
        verbose_name = 'отзыв'
        verbose_name_plural = 'отзывы'
        ordering = ['-pk']

    def __str__(self):
        return self.full_name
