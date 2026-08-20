from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from accounts.models import Branch, User

UserModel = get_user_model()


class Command(BaseCommand):
    help = (
        "Creates demo login accounts (one per role) so you can immediately "
        "test all dashboards. Safe to re-run — existing users are left "
        "untouched. Change these passwords before going anywhere near "
        "production.\n\n"
        "Customer sign-in is phone/OTP only from the storefront — use "
        "9000000001 on the Sign In / Sign Up page to reach demo_customer's "
        "account (the OTP is shown on-screen since there's no SMS gateway "
        "wired up). Staff (manager/delivery/admin) still sign in with "
        "username + password at /staff/login/."
    )

    def handle(self, *args, **options):
        branch, _ = Branch.objects.get_or_create(
            name="Yeshwanthpur Branch", defaults={"city": "Bengaluru"}
        )

        demo_users = [
            dict(
                username="demo_customer",
                password="Customer@123",
                role=User.Role.CUSTOMER,
                first_name="Demo",
                last_name="Customer",
                email="customer@example.com",
                phone="9000000001",
                branch=None,
            ),
            dict(
                username="yeshwanthpur_manager",
                password="Manager@123",
                role=User.Role.BRANCH_MANAGER,
                first_name="Yeshwanthpur",
                last_name="Manager",
                email="manager.yeshwanthpur@example.com",
                branch=branch,
            ),
            dict(
                username="yeshwanthpur_delivery",
                password="Delivery@123",
                role=User.Role.DELIVERY_PERSON,
                first_name="Yeshwanthpur",
                last_name="Rider",
                email="delivery.yeshwanthpur@example.com",
                branch=branch,
            ),
            dict(
                username="demo_superadmin",
                password="SuperAdmin@123",
                role=User.Role.SUPER_ADMIN,
                first_name="Super",
                last_name="Admin",
                email="admin@example.com",
                branch=None,
            ),
        ]

        for data in demo_users:
            username = data.pop("username")
            password = data.pop("password")
            if UserModel.objects.filter(username=username).exists():
                self.stdout.write(f"- {username} already exists, skipping.")
                continue
            user = UserModel(username=username, **data)
            user.set_password(password)
            user.full_clean(exclude=["password"])
            user.save()
            self.stdout.write(
                self.style.SUCCESS(f"Created {username} / {password} ({data['role']})")
            )

        self.stdout.write(self.style.SUCCESS("Done."))
