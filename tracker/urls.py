from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard_redirect, name='dashboard'),
    path('dashboard/customer/', views.customer_dashboard, name='customer_dashboard'),
    path('dashboard/admin/', views.admin_dashboard, name='admin_dashboard'),
    path('book/', views.book_courier, name='book_courier'),
    path('track/', views.track_parcel, name='track_parcel'),
    path('track/<str:tracking_id>/', views.track_parcel, name='track_parcel_id'),
    path('admin/update/<int:parcel_id>/', views.admin_update_status, name='admin_update_status'),
    path('admin/delete/<int:parcel_id>/', views.admin_delete_parcel, name='admin_delete_parcel'),
]
