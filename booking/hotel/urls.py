from tkinter.font import names

from django.urls import path
from .views import *


urlpatterns = [
    path('register/', RegisterView.as_view(), name='register_list'),
    path('login/', CustomLoginView.as_view(), name='login_list'),
    path('logout/', LogoutView.as_view(), name='logout_list'),
    path('user_profile/', UserProfileListAPIView.as_view(), name='user-list'),
    path('region/', RegionListAPIView.as_view(), name='region-list'),
    path('', HotelProfileListAPIView.as_view(), name='hotel-list'),
    path('<int:pk>/', HotelDetailView.as_view(), name='hotel-detail'),
    path('rooms/', RoomListCreateAPIView.as_view(), name='rooms-list-create'),
    path('rooms/<int:pk>/', RoomDetailView.as_view(), name='rooms-detail'),
    path('review/', ReviewListAPIView.as_view(), name='review-list-create'),
    path('review_create/', ReviewGreateView.as_view(), name='review_create'),
    path('review/<int:pk>/', ReviewDetailView.as_view(), name='review-detail'),
    path('booking/', BookingListCreateAPIView.as_view(), name='booking-list-create'),
    path('booking/<int:pk>/', BookingDetailView.as_view(), name='booking-detail'),
    path('favorite/', FavoriteListCreateAPIView.as_view(), name='favorite-list-create'),
    path('favorite/<int:pk>/', FavoriteDetailView.as_view(), name='favorite-detail'),
    path('my-hotels/', OwnerHotelsView.as_view(), name='owner_hotels' )

]
