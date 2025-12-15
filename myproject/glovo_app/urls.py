from .views import (UserProfileListAPIView, UserProfileDetailAPIView, CategoryListAPIView, CategoryDetailAPIView,
                    StoreListAPIView, StoreDetailAPIView,OrderVieSet, StoreViewSet,
                    CourierProductVieSet, ReviewCreateAPIView, ReviewEditAPIView, OrderStatusListView, OrderStatusDetailView)
from rest_framework import routers
from django.urls import path, include

router = routers.SimpleRouter()
router.register(r'store_create', StoreViewSet)
router.register(r'order', OrderVieSet)
router.register(r'courier', CourierProductVieSet)

urlpatterns = [
    path('', include(router.urls)),
    path('users/', UserProfileListAPIView.as_view(), name='user_list'),
    path('users/<int:pk>/', UserProfileDetailAPIView.as_view(), name='user_detail'),
    path('category/', CategoryListAPIView.as_view(), name='category_list'),
    path('category/<int:pk>/', CategoryDetailAPIView.as_view(), name='category_detail'),
    path('store/', StoreListAPIView.as_view(), name='store_list'),
    path('store/<int:pk>/', StoreDetailAPIView.as_view(), name='store_detail'),
    path('review/create/', ReviewCreateAPIView.as_view(), name='review_create' ),
    path('review/create/<int:pk>', ReviewEditAPIView.as_view(), name='review_edit' ),
    path('order/', OrderStatusListView.as_view(), name='order_list'),
    path('order/<int:pk>', OrderStatusDetailView.as_view(), name='order_detail'),
]
