from django.contrib import admin
from .models import *

# Register your models here.
admin.site.register(Neighborhood)
admin.site.register(Venue)
admin.site.register(CrowdReport)
admin.site.register(Review)