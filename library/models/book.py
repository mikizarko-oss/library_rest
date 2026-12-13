from django.db import models


class Book(models.Model):

    title = models.CharField(max_length=200)

    isbn = models.CharField(
        max_length=13,
        unique=True
    )

    author = models.ForeignKey(
        'library.Author',
        on_delete=models.PROTECT,
        related_name='books'
    )

    publication_year = models.PositiveIntegerField()

    total_copies = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ['title']

    def __str__(self):
        return self.title