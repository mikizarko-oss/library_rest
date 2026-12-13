from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from library.filters import BookFilter
from rest_framework import serializers

from library.models import Book
from library.serializers import (
    BookSerializer,
    LoanSerializer,
    BorrowSerializer
)
from library.services import LoanService


class BookViewSet(ModelViewSet):
    queryset = Book.objects.select_related('author').all()
    serializer_class = BookSerializer

    search_fields = ['title', 'author__last_name']
    filterset_class = BookFilter
    ordering_fields = ['title', 'publication_year']
    ordering = ['title']

    @action(detail=True, methods=['post'], url_path='borrow')
    def borrow(self, request, pk=None):
        input_serializer = BorrowSerializer(data=request.data)
        input_serializer.is_valid(raise_exception=True)

        loan = LoanService.borrow_book(
            book_id=pk,
            member_name=input_serializer.validated_data['member_name'],
            member_email=input_serializer.validated_data['member_email']
        )

        serializer = LoanSerializer(loan)

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )