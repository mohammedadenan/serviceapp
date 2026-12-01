from django.shortcuts import render
from rest_framework.generics import CreateAPIView,RetrieveUpdateDestroyAPIView,ListAPIView,RetrieveAPIView,DestroyAPIView,UpdateAPIView
from service.serializers import *
from service.models import *
from rest_framework.authentication import TokenAuthentication
from service.permissions import IsProviderOwner,IsCustomer,IsOwner,IsAdminIsOwner
from rest_framework.permissions import IsAuthenticated,IsAdminUser
from django.http import FileResponse
from django.shortcuts import get_object_or_404
from .idcard import generate_id_card
from django.db.models import Q
# Create your views here.


class RegistrationView(CreateAPIView):
    serializer_class=SignupSerilizers



class ProfileView(RetrieveUpdateDestroyAPIView):
    serializer_class=ProfileSerializer
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsProviderOwner]
    queryset=ProviderProfile.objects.all()

    def perform_create(self, serializer):
        return serializer.save(user=self.request.user)

    def get_queryset(self):
        return ProviderProfile.objects.filter(user=self.request.user)









class IDCardView(RetrieveAPIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsProviderOwner]

    def get_object(self):
        return get_object_or_404(ProviderProfile, user=self.request.user)

    def retrieve(self, request, *args, **kwargs):
        profile = self.get_object()
        if not profile.id_card:
            generate_id_card(profile)
        return FileResponse(profile.id_card.open("rb"), content_type="image/png")









class ServiceListView(ListAPIView):
    serializer_class=ServiceSerilaizer
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    queryset=ServiceCategory.objects.all()





class ServiceRetrieveView(RetrieveAPIView):
    serializer_class=ServiceCategorySerializer
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsCustomer]
    queryset=ServiceCategory.objects.all()




class BookingCreateView(CreateAPIView):
    serializer_class=BookingSerializer
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsCustomer]


    def perform_create(self, serializer):
        return serializer.save(owner=self.request.user)


class BookingListView(ListAPIView):
    serializer_class=BookingSerializer
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    queryset=Booking.objects.all()

    def get_queryset(self):
        user= self.request.user
        return Booking.objects.filter (Q(owner=user) | Q(worker__user=user))



class BookingRetrieveDeleteView(RetrieveAPIView,DestroyAPIView):
    serializer_class=BookingSerializer
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsOwner]
    queryset=Booking.objects.all()





class ProviderBookingRetrieveUpdateView(RetrieveAPIView,UpdateAPIView):
    serializer_class=BookingRetrieveSerialier
    permission_classes=[IsAuthenticated]
    authentication_classes=[TokenAuthentication]


    def get_queryset(self):
        return Booking.objects.filter(worker__user=self.request.user)

    def get(self, request, *args, **kwargs):
        return self.retrieve(request,*args,**kwargs)

    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)





class ComplaintView(CreateAPIView):
    serializer_class=ComplaintSerialzer
    permission_classes=[IsCustomer]
    authentication_classes=[TokenAuthentication]


    def perform_create(self, serializer):
        return serializer.save(owner=self.request.user)



class ComplaintListView(ListAPIView):
    queryset=Complaint.objects.all()
    serializer_class=ComplaintSerialzer
    permission_classes=[IsAdminIsOwner]
    authentication_classes=[TokenAuthentication]
    
    
    

    

class ComplaintRetrieveDelete(RetrieveAPIView):
    queryset=Complaint.objects.all()
    serializer_class=ComplaintSerialzer
    permission_classes=[IsAdminIsOwner]
    authentication_classes=[TokenAuthentication]




class complaint(DestroyAPIView):
    queryset=Complaint.objects.all()
    serializer_class=ComplaintSerialzer
    permission_classes=[IsOwner]
    authentication_classes=[TokenAuthentication]
    




class CreateReview(CreateAPIView):
    serializer_class=ReviewSerializer
    permission_classes=[IsCustomer]
    authentication_classes=[TokenAuthentication]


    def perform_create(self, serializer):
            return serializer.save(owner=self.request.user)



class ReviewListView(ListAPIView):
    queryset=Review.objects.all()
    serializer_class=ReviewSerializer
    permission_classes=[IsAuthenticated]
    authentication_classes=[TokenAuthentication]


    def get_queryset(self):
            user= self.request.user
            return Review.objects.filter (Q(owner=user) | Q(worker__user=user))



class RevieRetrieve(RetrieveAPIView):
    queryset=Review.objects.all()
    serializer_class=ReviewSerializer
    permission_classes=[IsAuthenticated]
    authentication_classes=[TokenAuthentication]
    
    
    def get_queryset(self):
        user= self.request.user
        return Review.objects.filter (Q(owner=user) | Q(worker__user=user))


class ReviewDelete(DestroyAPIView):
    queryset=Review.objects.all()
    serializer_class=ReviewSerializer
    permission_classes=[IsOwner]
    authentication_classes=[TokenAuthentication]





class ReplyCreateView(CreateAPIView):
    serializer_class=ReplySerializer
    permission_classes=[IsAdminUser]
    authentication_classes=[TokenAuthentication]



    def perform_create(self, serializer):
        return serializer.save(owner=self.request.user)


    

class ReplyView(ListAPIView):
    queryset=Reply.objects.all()
    serializer_class=ReplySerializer
    permission_classes=[IsAdminIsOwner]
    authentication_classes=[TokenAuthentication]



class ReplyRetrieveView(RetrieveAPIView):
    queryset=Reply.objects.all()
    serializer_class=ReplySerializer
    permission_classes=[IsCustomer]
    authentication_classes=[TokenAuthentication]


    # def get_queryset(self):
    #         return Reply.objects.filter(owner=self.request.user)
    

class ProviderRetriveView(RetrieveAPIView):
    queryset=ProviderProfile.objects.all()
    serializer_class=WorkerFindSerializer
    permission_classes=[IsCustomer]
    authentication_classes=[TokenAuthentication]








    


