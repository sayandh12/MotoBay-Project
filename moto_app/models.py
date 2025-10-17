from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Profile(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE)
    bio = models.TextField()
    email = models.EmailField()
    phone_no = models.IntegerField(null=True)

    def __str__(self):
        return self.user.username

class SellVehicle(models.Model):
    VEHICLE_TYPE_CHOICE =[
        ('car','Car'),
        ('bike','Bike'),
        ('scooter','Scooter'),
        ('other','Other'),
    ]
    owner = models.ForeignKey(User,on_delete=models.CASCADE)
    title = models.CharField(max_length=50)
    vehicle_type = models.CharField(max_length=100, choices=VEHICLE_TYPE_CHOICE)
    brand = models.CharField(max_length=50)
    model = models.CharField(max_length=50)
    year = models.IntegerField()
    price = models.DecimalField(max_digits=10,decimal_places=2)
    km_driven = models.PositiveIntegerField()
    description = models.TextField()
    posted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.vehicle_type}"

class VehicleImage(models.Model):
    vehicle = models.ForeignKey(SellVehicle, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='sell_vehicle')

    def __str__(self):
        return f'Image for {self.vehicle.title}'
    
class Favorite(models.Model):   
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="favorites")
    vehicle = models.ForeignKey(SellVehicle, on_delete=models.CASCADE, related_name="saved_by")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'vehicle') 

    def __str__(self):
        return f"{self.user.username} saved {self.vehicle.title}"
    

    