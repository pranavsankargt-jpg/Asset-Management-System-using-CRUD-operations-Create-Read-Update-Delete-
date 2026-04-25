from django.db import models
# Create your models here.
class Details(models.Model):
    asset_name=models.CharField(max_length=100)
    asset_code=models.IntegerField()
    category=models.CharField(max_length=100)
    price=models.IntegerField()
    purchase_date=models.DateField()
    condition=models.CharField(max_length=100)