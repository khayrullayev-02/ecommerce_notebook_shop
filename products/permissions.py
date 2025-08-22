from rest_framework import permissions


# har bir obyekt boyicha foydalanuvchi shu obyekt bn ishlashga haqlimi yoqmi tekshiradi
class IsOwnerOrReadOnly(permissions.BasePermission):
    def  has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True

        return obj.owner == request.user  # obyekt egasi aynan shu so'rovni yuborgan usermi


# BU shu endpointga kirishi mumkinmi aksinchaligini tekshiradi , lekin hali qaysi obyekyt bn ishlashni bilmaydi
class IsStaffOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user and request.user.is_staff

