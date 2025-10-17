from django.urls import path
from .views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('home',home,name='home'),
    path('login',loginpage,name='login'),
    path('register',register,name='register'),
    path('logout',logoutpage,name='logout'),
    path('sellvehicle',sell_vehicle,name='sell'),
    path('vehicle_details/<int:pk>/',vehicle_details,name='vehicle_details'),
    path('vehicle/<int:pk>/', toggle_save, name='toggle_save'),
    path('my-saved', my_saved, name='my_saved'),
    path('unsave/<int:vehicle_id>/', unsaved, name='unsave'),
    path('profilepage',profilepage,name='profile'),
    path('proedit',profiledit,name='proedit'),
    path('vehicle_filter', vehicle_filter, name='vehicle_filter'),
    path("vehicle/<int:pk>/edit/",edit_vehicle, name="edit_vehicle"),
    path("vehicle/<int:pk>/delete/",delete_vehicle, name="delete_vehicle"),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
