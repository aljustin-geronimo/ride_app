from rest_framework.views import APIView
from rest_framework.response import Response

class LogoutView(APIView):
    
    def post(self, request, *args, **kwargs):
       
        response = Response({"success": True, "message": "Logout successfully"})

        response.delete_cookie("access_token", path="/")
        response.delete_cookie("refresh_token", path="/api/token/refresh/")

        return response