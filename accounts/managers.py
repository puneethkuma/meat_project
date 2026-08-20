from django.contrib.auth.models import UserManager as DjangoUserManager


class UserManager(DjangoUserManager):
    """
    Custom manager so that `createsuperuser` (and any other code path that
    creates a superuser) automatically gets the SUPER_ADMIN role instead of
    defaulting to CUSTOMER.
    """

    def create_superuser(self, username, email=None, password=None, **extra_fields):
        # Import locally to avoid circular import at module load time.
        from .models import User

        extra_fields.setdefault('role', User.Role.SUPER_ADMIN)
        return super().create_superuser(username, email, password, **extra_fields)
