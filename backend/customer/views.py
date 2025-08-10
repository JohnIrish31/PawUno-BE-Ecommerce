from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db import connection
from .authentication import APIKeyAuthentication

class CreateCustomerAPIView(APIView):
    authentication_classes = [APIKeyAuthentication]  # your auth class
    permission_classes = []

    def post(self, request):
        data = request.data
        try:
            with connection.cursor() as cursor:
                # Prepare OUT params placeholders
                status_out = 0
                message_out = ""

                args = [
                    data.get('first_name'),
                    data.get('last_name'),
                    data.get('email'),
                    data.get('contact'),
                    data.get('password'),
                    status_out,
                    message_out
                ]

                # Call the stored procedure
                cursor.callproc('create_customer', args)

                # Fetch OUT params by running: SELECT @_create_customer_5, @_create_customer_6;
                cursor.execute("SELECT @_create_customer_5, @_create_customer_6")
                status_out, message_out = cursor.fetchone()

                return Response({
                    "status": status_out,
                    "message": message_out
                }, status=status.HTTP_200_OK if status_out == 200 else status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
