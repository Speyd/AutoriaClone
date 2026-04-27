from django.contrib import admin
from accounts.models.user.role import Role
from accounts.models.user.user import User


admin.site.register(Role)
@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    readonly_fields = ['created_at', 'last_online_at']
    exclude = ['password']
