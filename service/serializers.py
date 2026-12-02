from rest_framework import serializers
from service.models import *
from .idcard import generate_id_card





class SignupSerilizers(serializers.ModelSerializer):
    service_category=serializers.PrimaryKeyRelatedField(queryset=ServiceCategory.objects.all(),write_only=True,required=False)
    work_area=serializers.CharField(required=False)
    profile_image=serializers.ImageField(required=False)
    experiance=serializers.CharField(required=False)
    first_name=serializers.CharField(required=True)
    class Meta:
        model=CustomUser
        fields=["username","password","email","phone","role","service_category","work_area","profile_image","experiance","first_name"]
        read_only_fields=["id"]



    def validate(self, data):
        if data.get("role")=="worker":
            errors = {}
            if not data.get("service_category"):
                errors["service_category"]="service_category is required for worker"


            if not data.get("work_area"):
                errors["work_area"]="work_area is required  for worker "


            if not data.get("profile_image"):
                errors["profile_image"]="profile_image is required  for worker "


            if not data.get("experiance"):
                errors["experiance"]="experiance is required  for worker "

            if errors:
                raise serializers.ValidationError(errors)
        return data



    def create(self, validated_data):
        service_category=validated_data.pop('service_category',None)
        work_area=validated_data.pop('work_area',None)
        phone=validated_data.pop('phone')
        first_name=validated_data.get('first_name')
        experiance=validated_data.pop('experiance')
        profile_image=validated_data.pop('profile_image',None)
        user=CustomUser.objects.create_user(phone=phone,**validated_data)


        if user.role == 'worker':
            profile=ProviderProfile.objects.create(user=user,phone=phone,first_name=first_name,service_category=service_category,work_area=work_area,profile_image=profile_image,experiance=experiance)
            generate_id_card(profile) 
        return user





class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model=ProviderProfile
        fields="__all__"
        read_only_fields=["id","user","service_id","id_card"]



    
class ServiceSerilaizer(serializers.ModelSerializer):
    class Meta:
        model=ServiceCategory
        fields="__all__"
        read_only_fields=["id"]





class ProviderSerilaizer(serializers.ModelSerializer):
    class Meta:
        model=ProviderProfile
        fields=["id","first_name","profile_image"]



class ServiceCategorySerializer(serializers.ModelSerializer):
    providers=serializers.SerializerMethodField()
    class Meta:
        model=ServiceCategory
        fields=["id","name","description","service","providers"]


    def get_providers(self,obj):
        providers=ProviderProfile.objects.filter(service_category=obj.id)
        return ProviderSerilaizer(providers,many=True).data




class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model=Booking
        fields="__all__"
        read_only_fields=["id","owner"]

    def validate(self, data):
        provider = data['worker']
        category=data['service']

        if provider.service_category_id != category.id:
            raise serializers.ValidationError({"provider":"This Provider Was Not in This Category Please Select Correct Persson"})
        return data




class BookingRetrieveSerialier(serializers.ModelSerializer):
    class Meta:
        model=Booking
        fields="__all__"
        read_only_fields=[f.name for f in Booking._meta.fields if f.name != "status"]







class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model=Review
        fields="__all__"
        read_only_fields=["id","owner","created_at"]


    def validate_booking(self, booking):
        user=self.context['request'].user
        if user.role != 'customer':
            raise serializers.ValidationError("only Customers Can Only Submit Review")


        if booking.owner != user:
             raise serializers.ValidationError("This Is Not Your Booking")
       
        if booking.status != 'Completed':
            raise serializers.ValidationError("You Can Only Review  Completed  Bookings") 

        return booking
    

class ComplaintSerialzer(serializers.ModelSerializer):
    class Meta:
        model=Complaint
        fields="__all__"
        read_only_fields=["id","owner","created_at"]





    def validate(self, attrs):
             booking=attrs["booking"]
             worker=attrs["worker"]
    
             if booking.worker != worker:
                  raise serializers.ValidationError({
                       "worker":"You Are Not Able To Complaint Against This Provider"
                  })
             return attrs


    

    def validate_booking(self, booking):
            user=self.context['request'].user
            if user.role != 'customer':
                raise serializers.ValidationError("You Are Not Allowed To Complaint About This Booking")
            
            if booking.status not in ['Completed' , 'Accepted']:
                raise serializers.ValidationError("Complaint Can be Registered  Only For Completed or Accepted Bookings") 
            return booking


class ReplySerializer(serializers.ModelSerializer):
     class Meta:
        model=Reply
        fields="__all__"
        read_only_fields=["id","owner","created_at"]



    

class WorkerFindSerializer(serializers.ModelSerializer):
    review=serializers.SerializerMethodField()
    class Meta:
        model=ProviderProfile
        fields=["first_name","profile_image","experiance","service_category","work_area","phone","service_id","review"]

    def get_review(self,obj):
        reviews=Review.objects.filter(worker=obj)
        return ReviewSerializer(reviews,many=True).data




        
