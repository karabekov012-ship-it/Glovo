from django.shortcuts import render
from .models import (UserProfile, Store, Review, CourierProduct, Order, Category)
from .serializers import (UserProfileListSerializers, UserProfileDetailSerializers,
                          CourierProductSerializers, OrderStatusSerializers, StoreCreateSerializer,
                          OrderSerializers, CategoryListSerializers, CategoryDetailSerializers,
                          StoreListSerializers, StoreDetailSerializers, ReviewCreateSerializer)
from rest_framework import viewsets, generics
from django_filters.rest_framework import DjangoFilterBackend
from .filters import StoreFilterSet
from .permissions import ChekRolePermission, ChekCourierPermission, CreateStorePermission

class UserProfileListAPIView(generics.ListAPIView):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileListSerializers

    def get_queryset(self):
        return UserProfile.objects.filter(id=self.request.user.id)


class UserProfileDetailAPIView(generics.RetrieveAPIView):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileDetailSerializers

    def get_queryset(self):
        return UserProfile.objects.filter(id=self.request.user.id)


class CategoryListAPIView(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategoryListSerializers


class CategoryDetailAPIView(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategoryDetailSerializers

class StoreListAPIView(generics.ListAPIView):
    queryset = Store.objects.all()
    serializer_class = StoreListSerializers
    filter_backends = [DjangoFilterBackend]
    filterset_class = StoreFilterSet


class StoreViewSet(viewsets.ModelViewSet):
    queryset = Store.objects.all()
    serializer_class = StoreCreateSerializer
    permission_classes = [CreateStorePermission]

    def get_queryset(self):
        return Store.objects.filter(owner=self.request.user)


class StoreDetailAPIView(generics.RetrieveAPIView):
    queryset = Store.objects.all()
    serializer_class = StoreDetailSerializers


class OrderVieSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class =  OrderSerializers
    permission_classes = [ChekRolePermission]

    def get_queryset(self):
        return Order.objects.filter(client=self.request.user)


class OrderStatusListView(generics.ListAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderStatusSerializers

    def get_queryset(self):
        return Order.objects.filter(client=self.request.user)


class OrderStatusDetailView(generics.RetrieveAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderStatusSerializers

    def get_queryset(self):
        return Order.objects.filter(client=self.request.user)


class CourierProductVieSet(viewsets.ModelViewSet):
    queryset = CourierProduct.objects.all()
    serializer_class = CourierProductSerializers
    permission_classes = [ChekCourierPermission]


class ReviewCreateAPIView(generics.CreateAPIView):
    queryset =  Review.objects.all()
    serializer_class =  ReviewCreateSerializer
    permission_classes = [ChekRolePermission]


class ReviewEditAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewCreateSerializer
    permission_classes = [ChekRolePermission]

    def get_queryset(self):
        return Review.objects.filter(client=self.request.user)