from django.db import models

# Create your models here.
class Expence(models.Model):
    payee=models.CharField(max_length=100)
    amount=models.DecimalField(max_digits=10,decimal_places=2)
    purpose=models.TextField()
    dt=models.DateField()
    def __str__(self):
        return self.payee