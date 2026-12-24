from django.contrib import admin
from .models import TransportDetail
from .models import RouteDetail

class TransportDetailAdmin(admin.ModelAdmin):
    list_display = ('id','route','fees')
admin.site.register(TransportDetail,TransportDetailAdmin)

class RouteDetailAdmin(admin.ModelAdmin):
    list_display = ('id','route_name','distance','price')
admin.site.register(RouteDetail,RouteDetailAdmin)
    



