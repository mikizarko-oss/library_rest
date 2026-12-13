from rest_framework import mixins
from rest_framework.viewsets import GenericViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django.utils import timezone

from library.models import Loan
from library.serializers import LoanSerializer
from library.services import LoanService


class LoanViewSet(
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    GenericViewSet
):
    queryset = Loan.objects.select_related('book').all()
    serializer_class = LoanSerializer

    def get_queryset(self):
        queryset = super().get_queryset()

        overdue = self.request.query_params.get('overdue')

        if overdue and overdue.lower() == 'true':
            queryset = queryset.filter(
                due_date__lt=timezone.localdate(),
                return_date__isnull=True
            )

        return queryset

    @action(detail=True, methods=['post'], url_path='return')
    def return_book(self, request, pk=None):
        loan = LoanService.return_book(pk)

        serializer = self.get_serializer(loan)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )