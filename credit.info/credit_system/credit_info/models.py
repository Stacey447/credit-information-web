from django.db import models

class CreditInfo(models.Model):
    user_id = models.CharField(max_length=20, unique=True)
    credit_limit = models.DecimalField(max_digits=10, decimal_places=2)
    account_balance = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"Credit Info for User {self.user_id}"
