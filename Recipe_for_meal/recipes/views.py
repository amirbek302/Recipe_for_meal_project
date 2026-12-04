from django.shortcuts import render
from rest_framework import viewsets, generics

from .models import Recipe
from .permissions import ReadOnly, IsOwnerOrAdmin
from .serializers import RecipeSerializer


# Create your views here.

# ///////////////////////////////////////////////// #

class RecipeListAPIView(generics.ListAPIView):
    queryset = Recipe.objects.all()
    serializer_class = RecipeSerializer
    permission_classes = (ReadOnly,)
#           -----    -----     -----    -----    -----          #

class RecipeDetailAPIView(generics.RetrieveAPIView):
    queryset = Recipe.objects.all()
    serializer_class = RecipeSerializer
    permission_classes = (ReadOnly,)

# ///////////////////////////////////////////////// #

# ///////////////////////////////////////////////// #
class RecipeCreateAPIView(generics.CreateAPIView):
    queryset = Recipe.objects.all()
    serializer_class = RecipeSerializer
    permission_classes = (IsOwnerOrAdmin,)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class RecipeUpdateAPIView(generics.UpdateAPIView):
    queryset = Recipe.objects.all()
    serializer_class = RecipeSerializer
    permission_classes = (IsOwnerOrAdmin,)

class RecipeDeleteAPIView(generics.DestroyAPIView):
    queryset = Recipe.objects.all()
    serializer_class = RecipeSerializer
    permission_classes = (IsOwnerOrAdmin,)

#           -----    -----     -----    -----    -----          #
# ///////////////////////////////////////////////// #

