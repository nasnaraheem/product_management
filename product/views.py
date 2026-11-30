from django.shortcuts import render,get_object_or_404
from rest_framework.views import APIView
from rest_framework import permissions,authentication
from product.serializers import ProductSerializer
from rest_framework.response import Response
from product.models import Product
from accounts.permission import IsOwner

# Create your views here.
class ProductListCreateView(APIView):

    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]

    def get(self,request):
        qs=Product.objects.filter(user=request.user)
        serializer_instance=ProductSerializer(qs,many=True)
        return Response(serializer_instance.data)


    def post(self,request):

        form_data=request.data
        serializer_instance=ProductSerializer(data=form_data)
        if serializer_instance.is_valid():
            serializer_instance.save(user=request.user)
            return Response(serializer_instance.data)
        else:
            return Response(serializer_instance.errors)

class ProductRetriveUpdateDeleteView(APIView):

    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[IsOwner]

    def get(self,request,pk=None):

        qs=get_object_or_404(Product,id=pk)
        serializer_instance=ProductSerializer(qs)
        return Response(serializer_instance.data)

    def put(self,request,pk=None):
        
        instance=get_object_or_404(Product,id=pk)
        form_data=request.data
        serializer_instance=ProductSerializer(data=form_data,instance=instance)
        if serializer_instance.is_valid():
            serializer_instance.save(user=request.user)
            return Response(serializer_instance.data)
        else:
            return Response(serializer_instance.errors)

    def delete(self,request,pk=None):

        instance=get_object_or_404(Product,id=pk)
        instance.delete()
        return Response({"message": "deleted"})


    



