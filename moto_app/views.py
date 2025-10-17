from django.shortcuts import render,redirect,get_object_or_404
from .models import *
from .forms import *
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate,login,logout
from django.conf import settings
from django.core.mail import send_mail


# Create your views here.


def home(request):
    vehicles = SellVehicle.objects.all().order_by('-posted_at')
    return render(request, "home.html", {"vehicles": vehicles})

def loginpage(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('home')  # go to homepage
            else:
                return render(request, 'login.html', {'form': form, 'error': 'Invalid username or password'})
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})

def register(request):
    if request.method == 'POST':
        form= RegisterForm(request.POST)
        if form.is_valid():
            a = form.save()
            Profile.objects.create(user = a)
            send_mail(f'Welcome {a.username}','Hello Welcome to Motobay\nBuy and sell vehicles easily. MotoBay makes your journey smoother', settings.EMAIL_HOST_USER, [a.email])
            return redirect(loginpage)
    else:
        form = RegisterForm()
    return render(request,'register.html',{'form':form})

def logoutpage(request):
    logout(request)
    return redirect(home)


@login_required
def sell_vehicle(request):
    if request.method == 'POST':
        form = SellVehicleForm(request.POST, request.FILES)
        if form.is_valid():
            vehicle = form.save(commit=False)  # don't save yet
            vehicle.owner = request.user               # set the owner
            vehicle.save()


            # Save up to 4 images
            for img_field in ['image1', 'image2', 'image3', 'image4']:
                image = form.cleaned_data.get(img_field)
                if image:
                    VehicleImage.objects.create(vehicle=vehicle, image=image)

            return redirect('home')  # adjust redirect as needed
    else:
        form = SellVehicleForm()

    return render(request, 'sell_vehicle.html', {'vehicle_form': form})

def vehicle_details(request,pk):
    vehicle = get_object_or_404(SellVehicle , pk = pk)
    return render(request, 'vehicle_details.html',{'vehicle':vehicle})

@login_required
def toggle_save(request, pk):
    vehicle = get_object_or_404(SellVehicle, id=pk)
    saved, created = Favorite.objects.get_or_create(user=request.user, vehicle=vehicle)
    if not created:
        saved.delete()  # remove if already saved
    return redirect('vehicle_details', pk=vehicle.id)

@login_required
def my_saved(request):
    saved_vehicles = Favorite.objects.filter(user=request.user).select_related('vehicle')
    return render(request, 'my_saved.html', {'saved_vehicles': saved_vehicles})

@login_required
def unsaved(request, vehicle_id):
    favorite = get_object_or_404(Favorite, user=request.user, vehicle_id=vehicle_id)
    favorite.delete()
    return redirect(my_saved)

@login_required
def profilepage(request):
    user_vehicles = SellVehicle.objects.filter(owner=request.user).order_by("-posted_at")
    profile, created = Profile.objects.get_or_create(user=request.user)
    return render(request, "profile.html", {"vehicles": user_vehicles,'profile':profile})

def profiledit(request):
    pro = Profile.objects.get(user = request.user)
    if request.method == 'POST':
        form = ProfileForm(request.POST,instance=pro)
        if form.is_valid():
            form.save()
            return redirect(profilepage)
    else:
        form = ProfileForm(instance=pro)
    return render(request,'profile_edit.html',{'form':form})

def vehicle_filter(request):
    category = request.GET.get('vehicle_type')  # get category from URL
    if category:
        vehicles = SellVehicle.objects.filter(vehicle_type=category)
    else:
        vehicles = SellVehicle.objects.all()
    return render(request, "vehicle_filter.html", {"vehicles": vehicles})

@login_required
def edit_vehicle(request, pk):
    vehicle = get_object_or_404(SellVehicle, id=pk, owner=request.user)
    if request.method == "POST":
        form = SellVehicleForm(request.POST, request.FILES, instance=vehicle)
        if form.is_valid():
            form.save()
            return redirect("vehicle_details", pk=vehicle.id)
    else:
        form = SellVehicleForm(instance=vehicle)
    return render(request, "edit_vehicle.html", {"form": form})

@login_required
def delete_vehicle(request, pk):
    vehicle = get_object_or_404(SellVehicle, id=pk, owner=request.user)
    if request.method == "POST":
        vehicle.delete()
        return redirect(profilepage)
    return render(request, "delete_vehicle.html", {"vehicle": vehicle})
