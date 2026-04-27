from django.utils import timezone
from accounts.models.user.user import User

class UpdateLastOnlineMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)

        user_id = request.session.get('user_id')

        if user_id:
            try:
                user = User.objects.get(id=user_id)
                user.last_online_at = timezone.now()
                user.save(update_fields=["last_online_at"])
            except User.DoesNotExist:
                pass

        return response
    