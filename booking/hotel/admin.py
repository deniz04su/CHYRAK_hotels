from django.contrib import admin
from .models import *

class ImageHotelInline(admin.TabularInline):
    model = ImageHotel
    extra = 1

class ImageRoomInline(admin.TabularInline):
    model = ImageRoom
    extra = 1

class HotelAdmin(admin.ModelAdmin):
    inlines = [ImageHotelInline]  # 'Inlines' -> 'inlines'

class RoomAdmin(admin.ModelAdmin):
    inlines = [ImageRoomInline]  # 'Inlines' -> 'inlines'

admin.site.register(UserProfile)
admin.site.register(Region)
admin.site.register(Hotel, HotelAdmin)
admin.site.register(Room, RoomAdmin)
admin.site.register(Review)
admin.site.register(Booking)
admin.site.register(Favorite)
