from rest_framework import serializers

from library.models import Loan


class LoanSerializer(serializers.ModelSerializer):

    book_title = serializers.CharField(
        source='book.title',
        read_only=True
    )

    is_returned = serializers.BooleanField(read_only=True)

    is_overdue = serializers.BooleanField(read_only=True)

    class Meta:
        model = Loan

        fields = [
            'id',
            'book',
            'book_title',
            'member_name',
            'member_email',
            'loan_date',
            'due_date',
            'return_date',
            'is_returned',
            'is_overdue',
        ]

        read_only_fields = [
            'id',
            'loan_date',
            'return_date',
            'is_returned',
            'is_overdue',
        ]

class BorrowSerializer(serializers.Serializer):
    member_name = serializers.CharField(max_length=150)
    member_email = serializers.EmailField()