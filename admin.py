from django.contrib import admin
from .models import *
import utils.transport
import utils.session
# Register your models here.
admin.site.register(Subscription)