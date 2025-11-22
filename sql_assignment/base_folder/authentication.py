from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.exceptions import AuthenticationFailed

class CustomJWTAuthentication(JWTAuthentication):
    def authenticate(self, request):
        # import pdb; pdb.set_trace();
        result = super().authenticate(request)
        if result is None:
            raise AuthenticationFailed("Token missing")
        return result