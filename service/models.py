from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class CustomUser(AbstractUser):
    phone=models.PositiveIntegerField(unique=True)
    ROLE=[
        ('customer','Customer'),
        ('worker','Worker')
    ]
    role=models.CharField(max_length=100,choices=ROLE,default="customer")


class ServiceCategory(models.Model):
    SERVICE_CATEGORY_CHOICES = [
    ('plumbing', 'Plumbing'),
    ('electrical', 'Electrical Works'),
    ('cleaning', 'Cleaning Services'),
    ('appliance_repair', 'Appliance Repair'),
    ('welding', 'Welding Works'),
    ('aluminium_glass', 'Aluminium & Glass Works'),
    ('waterproofing', 'Waterproofing'),
    ('inverter_ups', 'Inverter & UPS Services'),
    ]
    name=models.CharField(max_length=100)
    description=models.TextField()
    service=models.CharField(max_length=100,choices=SERVICE_CATEGORY_CHOICES)

    def __str__(self):
        return self.name


class ProviderProfile(models.Model):
    user=models.OneToOneField(CustomUser,on_delete=models.CASCADE,related_name="profile")
    first_name=models.CharField(max_length=100)
    service_category=models.ForeignKey(ServiceCategory,on_delete=models.CASCADE,related_name="worker")
    phone=models.PositiveIntegerField(unique=True)
    work_area=models.CharField(max_length=100)
    joining_date=models.DateTimeField(auto_now_add=True)
    profile_image=models.ImageField(upload_to="worker_profile")
    experiance=models.CharField(max_length=100)
    service_id = models.CharField(max_length=20, unique=True, null=True, blank=True, editable=False)
    id_card = models.ImageField(upload_to="id_cards/", null=True, blank=True)
    def __str__(self):
            return self.first_name



    



    

class Booking(models.Model):
    owner=models.ForeignKey(CustomUser,on_delete=models.CASCADE,related_name="booking")
    worker=models.ForeignKey(ProviderProfile,on_delete=models.CASCADE,related_name="provider_booking")
    service=models.ForeignKey(ServiceCategory,on_delete=models.CASCADE,related_name="booking")
    complaint=models.CharField(max_length=100)
    location=models.CharField(max_length=100)
    address=models.CharField(max_length=100)
    landmark=models.CharField(max_length=100)
    WORK_TYPE_CHOICES = (
    ('Minor Work', 'Minor Work'),
    ('Partial Work', 'Partial Work'),
    ('Full Work', 'Full Work'),
    )

    work=models.CharField(max_length=100,choices=WORK_TYPE_CHOICES,null=True)
    contact=models.PositiveIntegerField()

    BOOKING_STATUS_CHOICES = [
    ('Pending', 'Pending'),
    ('Accepted', 'Accepted'),
    ('Completed', 'Completed'),
    ('Reject', 'Rejected'),
    ]
    status=models.CharField(max_length=100,choices=BOOKING_STATUS_CHOICES,default="pending")
    prefered_date=models.DateTimeField(null=True)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
            return self.complaint
    





class Complaint(models.Model):
    owner=models.ForeignKey(CustomUser,on_delete=models.CASCADE,related_name="complaint")
    worker=models.ForeignKey(ProviderProfile,on_delete=models.CASCADE,related_name="worker_complaint")
    booking=models.ForeignKey(Booking,on_delete=models.CASCADE,related_name="booking_complaint")

    COMPLAINT_CHOICES = [
    ('poor_behaviour', 'Poor Behaviour'),
    ('poor_work', 'Poor Work Quality'),
    ('incomplete_work', 'Incomplete Work'),
    ('late_arrival', 'Late Arrival'),
    ('overcharging', 'Overcharging'),
    ('other', 'Other')
    ]
    complaint=models.CharField(max_length=100,choices=COMPLAINT_CHOICES)
    description=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)





class Reply(models.Model):
    owner=models.ForeignKey(CustomUser,on_delete=models.CASCADE,related_name="reply")
    complaint=models.ForeignKey(Complaint,on_delete=models.CASCADE,related_name="reply")
    reply=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)





class Review(models.Model):
    owner=models.ForeignKey(CustomUser,on_delete=models.CASCADE,related_name="review")
    worker=models.ForeignKey(ProviderProfile,on_delete=models.CASCADE,related_name="worker_review")
    booking=models.ForeignKey(Booking,on_delete=models.CASCADE,related_name="booking")

    RATING_OPTION=[
        ('1','*'),
        ('2','* *'),
        ('3','* * *'),
        ('4','* * * *'),
        ('5','* * * * *')
    ]
    rating=models.CharField(max_length=100,choices=RATING_OPTION)
    description=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)














