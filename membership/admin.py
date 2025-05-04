from django.contrib import admin
from .models import Membership



class MembershipAdmin(admin.ModelAdmin):  
    list_display = ('name','user','amount', 'start_date','end_date') 


admin.site.register(Membership,MembershipAdmin)