from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from phonenumber_field.modelfields import PhoneNumberField


class UserProfile(AbstractUser):
    image = models.ImageField(upload_to='user_image', null=True, blank=True)
    age = models.PositiveSmallIntegerField(
        default=0,
        null=True,
        blank=True,
        validators=[MinValueValidator(18), MaxValueValidator(70)]
    )
    USER_ROLE = (
        ('client', 'client'),
        ('owner', 'owner')
    )
    user_role = models.CharField(max_length=10, choices=USER_ROLE, default='client')
    phone_number = PhoneNumberField(region='KG', null=True, blank=True)

    def __str__(self):
        return self.username


class Region(models.Model):
    region_name = models.CharField(max_length=100)

    def __str__(self):
        return self.region_name


class Hotel(models.Model):
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    region = models.ForeignKey(Region, on_delete=models.CASCADE)
    hotel_name = models.CharField(max_length=100)
    address = models.CharField(max_length=300)
    image = models.ImageField(upload_to='base_hotel_image')
    description = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.hotel_name

    def get_avg_rating(self, ):
        reviews = self.review_hotel.all()
        if reviews.exites:
            return round(sum(review.rating for review in reviews) / reviews.count(), 1)
        return 0


class ImageHotel(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='images_hotel')
    images = models.ImageField(upload_to='hotel_image')

    def __str__(self):
        return f"Image of {self.hotel.hotel_name}"


class Room(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='rooms_hotel')
    number_room = models.PositiveSmallIntegerField(default=0)
    count_room = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    ROOM_CHOICES = (
        ('Бощ', 'бощ'),
        ('Алынгвн', 'Алынган'),
        ('бош эмес', 'бош эмес')
    )
    start_room = models.CharField(max_length=10, choices=ROOM_CHOICES, default='бощ')
    price = models.PositiveSmallIntegerField(default=0)

    def __str__(self):
        return f"{self.hotel.hotel_name} - Room {self.number_room}"


class ImageRoom(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='image_room')
    Image = models.ImageField(upload_to='image_room')

    def __str__(self):
        return f"Image of Room {self.room.number_room} at {self.room.hotel.hotel_name}"


class Review(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='review_hotel')
    rating = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
    )
    comment = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Review by {self.user.username} for {self.hotel.hotel_name}"


class Booking(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    room = models.ForeignKey('Room', on_delete=models.CASCADE)
    check_in = models.DateField()
    check_out = models.DateField()
    older = models.PositiveSmallIntegerField(default=0)
    children = models.PositiveSmallIntegerField(default=0, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    total_amount = models.PositiveSmallIntegerField(default=0, null=True, blank=True)

    BOOKING_STATUS = (
        ('баш тарту', 'баш тарту'),
        ('брон кылуу', 'брон кылуу')
    )
    status = models.CharField(max_length=20, choices=BOOKING_STATUS, default='брон кылуу')

    def __str__(self):
        return f"Booking by {self.user.username} for Room {self.room.number_room}"

    def save(self, *args, **kwargs):
        if self.room.status_room == 'занят':
            raise ValueError("Эта комната занята")
        elif self.room.status_room == 'забронирован':
            raise ValueError("Эта комната уже забронирована")
        elif self.room.status_room == 'свободен':
            self.room.status_room = 'забронирован'
            self.room.save()

        super().save(*args, **kwargs)


class Favorite(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    like = models.BooleanField(default=False)

    def __str__(self):
        return f"Favorite: {self.user.username} - {self.hotel.hotel_name} Room {self.room.number_room}"
