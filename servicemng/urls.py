"""
URL configuration for servicemng project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from service.views import *
from rest_framework.authtoken.views import obtain_auth_token

urlpatterns = [
    path('admin/', admin.site.urls),
    path('register',RegistrationView.as_view()),
    path('login',obtain_auth_token),
    path('id-card/<int:pk>',IDCardView.as_view()),
    path('profile/<int:pk>',ProfileView.as_view()),
    path('services',ServiceListView.as_view()),
    path('services/<int:pk>',ServiceRetrieveView.as_view()),
    path('provider/<int:pk>',ProviderRetriveView.as_view()),
    path('booking',BookingCreateView.as_view()),
    path('bookings',BookingListView.as_view()),
    path('bookings/<int:pk>',BookingRetrieveDeleteView.as_view()),
    path('status/<int:pk>',ProviderBookingRetrieveUpdateView.as_view()),
    path('complaint',ComplaintView.as_view()),
    path('complaints',ComplaintListView.as_view()),
    path('complaints/<int:pk>',ComplaintRetrieveDelete.as_view()),
    path('review',CreateReview.as_view()),
    path('reviews',ReviewListView.as_view()),
    path('reviews/<int:pk>',RevieRetrieve.as_view()),
    path('delete-review/<int:pk>',ReviewDelete.as_view()),
    path('reply',ReplyCreateView.as_view()),
    path('replys',ReplyView.as_view()),
    path('replys/<int:pk>',ReplyRetrieveView.as_view())


]
