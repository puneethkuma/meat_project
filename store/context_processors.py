def notifications(request):
    """Makes a small, ready-to-render slice of the current user's
    notifications available in every template (the notification bell
    in the storefront header and the branch-manager dashboard topbar).

    Kept deliberately cheap: only the 8 most recent rows are fetched
    for the dropdown preview, plus a fast unread count for the badge.
    The full list is loaded lazily via the /notifications/ JSON
    endpoint the first time the bell is opened.
    """
    if not request.user.is_authenticated:
        return {}

    from .models import Notification

    unread_count = Notification.objects.filter(
        recipient=request.user, is_read=False
    ).count()
    recent = Notification.objects.filter(recipient=request.user).order_by(
        "-created_at"
    )[:8]

    return {
        "nav_unread_count": unread_count,
        "nav_notifications": recent,
    }
