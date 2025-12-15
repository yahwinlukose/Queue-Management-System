from django.contrib import admin
from .models import Hospital, Specialization,Doctor,Token

admin.site.register(Hospital)
admin.site.register(Specialization)
admin.site.register(Doctor)
admin.site.register(Token)
# Register your models here.
