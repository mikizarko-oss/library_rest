from rest_framework import serializers
from django.utils import timezone

from library.models import Book


class BookSerializer(serializers.ModelSerializer):

    author_name = serializers.CharField(
        source='author.first_name',
        read_only=True
    )

    author_last_name = serializers.CharField(
        source='author.last_name',
        read_only=True
    )

    available_copies = serializers.SerializerMethodField()

    class Meta:
        model = Book

        fields = [
            'id',
            'title',
            'isbn',
            'author',
            'author_name',
            'author_last_name',
            'publication_year',
            'total_copies',
            'available_copies',
        ]

        read_only_fields = [
            'id',
            'available_copies',
        ]

    def get_available_copies(self, obj):
        active_loans = obj.loans.filter(
            return_date__isnull=True
        ).count()

        return obj.total_copies - active_loans

    def validate_isbn(self, value):
        if not value.isdigit() or len(value) not in [10, 13]:
            raise serializers.ValidationError(
                'ISBN mora sadržati tačno 10 ili 13 cifara.'
            )

        return value

    def validate_publication_year(self, value):
        current_year = timezone.now().year

        if value > current_year:
            raise serializers.ValidationError(
                'Godina izdanja ne može biti u budućnosti.'
            )

        return value

    def validate_total_copies(self, value):
        if value < 0:
            raise serializers.ValidationError(
                'Broj primeraka ne može biti negativan.'
            )

        return value