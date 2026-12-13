from django.db import models


class Loan(models.Model):

    book = models.ForeignKey(
        'library.Book',
        on_delete=models.PROTECT,
        related_name='loans'
    )

    member_name = models.CharField(max_length=150)

    member_email = models.EmailField()

    loan_date = models.DateField(auto_now_add=True)

    due_date = models.DateField()

    return_date = models.DateField(
        null=True,
        blank=True
    )

    class Meta:
        ordering = ['-loan_date']

    def __str__(self):
        return f'{self.book.title} - {self.member_name}'

    @property
    def is_returned(self):
        return self.return_date is not None

    @property
    def is_overdue(self):
        from django.utils import timezone

        return (
            self.return_date is None
            and self.due_date < timezone.localdate()
        )