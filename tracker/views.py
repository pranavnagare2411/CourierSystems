from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import CustomUser, Parcel, TrackingHistory
from .forms import UserRegistrationForm, UserLoginForm, BookCourierForm, StatusUpdateForm

def home(request):
    # Quick track via search form on home page
    query = request.GET.get('tracking_id', '').strip()
    if query:
        return redirect('track_parcel_id', tracking_id=query)
    return render(request, 'tracker/home.html')


def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Registration successful! Please log in.")
            return redirect('login')
    else:
        form = UserRegistrationForm()
    return render(request, 'tracker/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = UserLoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"Welcome back, {user.name}!")
                return redirect('dashboard')
            else:
                messages.error(request, "Invalid username or password.")
    else:
        form = UserLoginForm()
    return render(request, 'tracker/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('home')


@login_required
def dashboard_redirect(request):
    # Helper redirect based on role
    if request.user.role == 'admin':
        return redirect('admin_dashboard')
    return redirect('customer_dashboard')


@login_required
def customer_dashboard(request):
    if request.user.role != 'customer':
        return redirect('admin_dashboard')
    
    user_parcels = Parcel.objects.filter(user=request.user).order_by('-booking_date')
    
    # Calculate stats
    total_parcels = user_parcels.count()
    delivered_count = user_parcels.filter(status='Delivered').count()
    pending_count = user_parcels.filter(status='Booked').count()
    # In transit represents either Dispatched or In Transit
    in_transit_count = user_parcels.filter(status__in=['Dispatched', 'In Transit']).count()

    context = {
        'parcels': user_parcels,
        'total_parcels': total_parcels,
        'delivered_count': delivered_count,
        'pending_count': pending_count,
        'in_transit_count': in_transit_count,
    }
    return render(request, 'tracker/customer_dashboard.html', context)


@login_required
def book_courier(request):
    if request.user.role != 'customer':
        messages.error(request, "Admins cannot book couriers. Use a customer account.")
        return redirect('admin_dashboard')
        
    if request.method == 'POST':
        form = BookCourierForm(request.POST)
        if form.is_valid():
            parcel = form.save(commit=False)
            parcel.user = request.user
            parcel.save()
            messages.success(request, f"Courier booked successfully! Tracking ID: {parcel.tracking_id}")
            return redirect('customer_dashboard')
    else:
        form = BookCourierForm()
    return render(request, 'tracker/book_courier.html', {'form': form})


def track_parcel(request, tracking_id=None):
    parcel = None
    history = None
    search_query = tracking_id or request.GET.get('tracking_id', '').strip()
    
    if search_query:
        try:
            parcel = Parcel.objects.get(tracking_id=search_query)
            history = parcel.history.all().order_by('updated_at')
        except Parcel.DoesNotExist:
            messages.error(request, f"No parcel found with Tracking ID: {search_query}")
            
    return render(request, 'tracker/track_parcel.html', {
        'parcel': parcel,
        'history': history,
        'search_query': search_query
    })


@login_required
def admin_dashboard(request):
    if request.user.role != 'admin':
        messages.error(request, "Access denied. Admins only.")
        return redirect('customer_dashboard')
        
    all_parcels = Parcel.objects.all().order_by('-booking_date')
    return render(request, 'tracker/admin_dashboard.html', {'parcels': all_parcels})


@login_required
def admin_update_status(request, parcel_id):
    if request.user.role != 'admin':
        messages.error(request, "Access denied. Admins only.")
        return redirect('customer_dashboard')
        
    parcel = get_object_or_404(Parcel, id=parcel_id)
    
    if request.method == 'POST':
        form = StatusUpdateForm(request.POST, instance=parcel)
        if form.is_valid():
            updated_parcel = form.save(commit=False)
            location = form.cleaned_data['location']
            updated_parcel.save()
            
            # Record tracking history with input location
            TrackingHistory.objects.create(
                parcel=updated_parcel,
                status=updated_parcel.status,
                location=location
            )
            
            messages.success(request, f"Status for {parcel.tracking_id} updated successfully!")
            return redirect('admin_dashboard')
    else:
        form = StatusUpdateForm(instance=parcel, initial={'location': 'Transit Facility'})
        
    return render(request, 'tracker/admin_update_status.html', {
        'form': form,
        'parcel': parcel
    })


@login_required
def admin_delete_parcel(request, parcel_id):
    if request.user.role != 'admin':
        messages.error(request, "Access denied. Admins only.")
        return redirect('customer_dashboard')
        
    parcel = get_object_or_404(Parcel, id=parcel_id)
    tracking_id = parcel.tracking_id
    parcel.delete()
    messages.success(request, f"Parcel {tracking_id} deleted successfully.")
    return redirect('admin_dashboard')
