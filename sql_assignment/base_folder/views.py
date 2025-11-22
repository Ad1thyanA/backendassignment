from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.status import HTTP_200_OK

class AbstractAPIView(APIView):

    def response_data(self, data, **kwargs):
        """
        Unified response format for all APIs.
        """
        status_code = kwargs.pop('status', HTTP_200_OK)
        headers = kwargs.pop('headers', {})

        response_data = {
            'data': data,
            'success': True
        }

        # Optional extra fields (like message, count, etc.)
        if kwargs:
            response_data.update(kwargs)

        return Response(response_data, status=status_code, headers=headers)