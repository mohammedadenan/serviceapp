from django.contrib import admin
from service.models import ServiceCategory,ProviderProfile,CustomUser,Booking
from rest_framework.authtoken.models import Token
# Register your models here.


admin.site.register(ServiceCategory)
admin.site.register(ProviderProfile)
admin.site.register(CustomUser)
admin.site.register(Booking)


