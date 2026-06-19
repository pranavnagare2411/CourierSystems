from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Parcel, TrackingHistory

class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ['username', 'name', 'email', 'phone', 'role', 'is_staff']
    fieldsets = UserAdmin.fieldsets + (
        (None, {'fields': ('name', 'phone', 'role')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {'fields': ('name', 'phone', 'role')}),
    )

class ParcelAdmin(admin.ModelAdmin):
    list_display = ['tracking_id', 'sender_name', 'receiver_name', 'weight', 'status', 'booking_date']
    search_fields = ['tracking_id', 'sender_name', 'receiver_name']
    list_filter = ['status', 'courier_type']

class TrackingHistoryAdmin(admin.ModelAdmin):
    list_display = ['parcel', 'status', 'location', 'updated_at']
    search_fields = ['parcel__tracking_id']
    list_filter = ['status']

admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(Parcel, ParcelAdmin)
admin.site.register(TrackingHistory, TrackingHistoryAdmin)
