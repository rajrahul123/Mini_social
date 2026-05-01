

# Register your models here.
from django.contrib import admin
from .models import *

admin.site.register(Profile)
admin.site.register(Post)
admin.site.register(Comment)
admin.site.register(Follow)
admin.site.register(Notification)
admin.site.register(Message)
admin.site.register(Reel)
admin.site.register(Story)