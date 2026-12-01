from rest_framework.permissions import BasePermission
from service.models import CustomUser



class IsProviderOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.user.role != 'worker':
            return False
        if isinstance(obj,CustomUser):
            return request.user==obj
        return request.user==obj.user

    

class IsCustomer(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == "customer"


    

class IsOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        if isinstance(obj,CustomUser):
            return request.user==obj
        return request.user==obj.owner



class IsAdminIsOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.owner== request.user or request.user.is_superuser
