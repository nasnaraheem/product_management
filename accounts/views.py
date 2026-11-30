from django.shortcuts import render
from accounts.serializers import UserSerializer
from rest_framework.views import APIView
from rest_framework.response import Response

# Create your views here.
class SignUpView(APIView):

    def post(self,request):
        form_data=request.data
        serilaizer_instance=UserSerializer(data=form_data)
        if serilaizer_instance.is_valid():
            serilaizer_instance.save()
            return Response(serilaizer_instance.data)
        else:
            return Response(serilaizer_instance.errors)
