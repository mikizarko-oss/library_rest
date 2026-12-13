from datetime import timedelta

from django.db import transaction
from django.db.models import Count, Q
from django.utils import timezone
from rest_framework.exceptions import ValidationError

from library.models import Book, Loan


class LoanService:

    @staticmethod
    @transaction.atomic
    def borrow_book(book_id, member_name, member_email):
        book = Book.objects.select_for_update().filter(pk=book_id).first()

        if book is None:
            raise ValidationError({'book': 'Knjiga ne postoji.'})

        # Provera maksimalnog broja aktivnih pozajmica
        active_member_loans = Loan.objects.filter(
            member_email=member_email,
            return_date__isnull=True
        ).count()

        if active_member_loans >= 3:
            raise ValidationError({
                'detail': 'Član ne može imati više od 3 aktivne pozajmice.'
            })

        # Provera dostupnosti knjige
        active_loans = book.loans.filter(
            return_date__isnull=True
        ).count()

        available_copies = book.total_copies - active_loans

        if available_copies <= 0:
            raise ValidationError({
                'detail': 'Nema slobodnih primeraka knjige.'
            })

        today = timezone.localdate()

        loan = Loan.objects.create(
            book=book,
            member_name=member_name,
            member_email=member_email,
            due_date=today + timedelta(days=14)
        )

        return loan

    @staticmethod
    @transaction.atomic
    def return_book(loan_id):

        loan = Loan.objects.select_for_update().filter(
            pk=loan_id
        ).first()

        if loan is None:
            raise ValidationError(
                {'loan': 'Pozajmica ne postoji.'}
            )

        if loan.return_date is not None:
            raise ValidationError(
                {'detail': 'Knjiga je već vraćena.'}
            )

        loan.return_date = timezone.localdate()

        loan.save(update_fields=['return_date'])

        return loan