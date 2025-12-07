from rest_framework import serializers
from .models import *
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username', 'email', 'password', 'first_name', 'last_name', 'age',
                  'phone_number', 'user_role']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }

class UserProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model=UserProfile
        fields=['id', 'username', 'age', 'user_role', 'phone_number']


class UserProfileSimpleSerializers(serializers.ModelSerializer):
    class Meta:
        model=UserProfile
        fields=[ 'username', ]

class RegionSerializers(serializers.ModelSerializer):
    class Meta:
        model = Region
        fields=['region_name']


class HotellistSerializers(serializers.ModelSerializer):
    region = RegionSerializers()
    avg_rating = serializers.SerializerMethodField()

    class Meta:
        model = Hotel
        fields = ['id', 'image', 'hotel_name', 'region', 'avg_rating']

    def get_avg_rating(self, obj):
        if hasattr(obj, 'reviews'):
            return obj.reviews.aggregate(models.Avg('rating'))['rating__avg'] or 0
        return 0


class ImageHotelSerializers(serializers.ModelSerializer):
    class Meta :
        model=ImageHotel
        fields=['images']


class ImageRoomSerializers(serializers.ModelSerializer):
    class Meta :
        model=ImageRoom
        fields=['Image']


class RoomSerializers(serializers.ModelSerializer):
    image_room=ImageRoomSerializers(read_only=True, many=True)
    class Meta:
        model=Room
        fields=['number_room','start_room','price', 'image_room']


class ReviewSimpleSerializers(serializers.ModelSerializer):
    user=UserProfileSimpleSerializers()
    class Meta:
        model=Review
        fields=['id','user','rating','comment']

class HotelDetailSerializers(serializers.ModelSerializer):
    owner = UserProfileSerializers(read_only=True)
    images_hotel = ImageHotelSerializers(many=True, read_only=True)
    rooms_hotel = RoomSerializers(read_only=True, many=True)
    review_hotel = ReviewSimpleSerializers(many=True, read_only=True)
    avg_rating = serializers.SerializerMethodField()

    class Meta:
        model = Hotel
        fields = [
            'id',
            'hotel_name',
            'avg_rating',
            'address',
            'image',
            'images_hotel',
            'description',
            'owner',
            'rooms_hotel',
            'review_hotel'
        ]


    def get_avg_rating(self, obj):
        if hasattr(obj, 'reviews'):
            avg = obj.reviews.aggregate(models.Avg('rating'))['rating__avg']
            return round(avg or 0, 1)
        return 0

class RoomDetailSerializers(serializers.DateTimeField):
    image_room=ImageRoomSerializers
    class Meta:
        fields=['hotel','number_room','status_room','price']




class BookingSerializers(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ['id', 'user', 'room', 'check_in', 'check_out', 'status']


class FavoriteSerializers(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = ['id', 'user', 'hotel', 'room', 'like']




class ReviewSerializers(serializers.ModelSerializer):
    user=UserProfileSimpleSerializers()
    hotel=HotellistSerializers()
    class Meta:
        model=Review
        fields=['id','user','hotel','rating','comment']





class ReviewGreateSerializers(serializers.ModelSerializer):

    class Meta:
        model=Review
        fields=['id','user','hotel','rating','comment']




















