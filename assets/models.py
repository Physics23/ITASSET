from django.db import models

# Create your models here.



STATUS_CHOICES = [
    
    ('Available', 'Available'),
    ('In Use', 'In Use'),
    ('In Repair', 'In Repair'),
    ('Lost', 'Lost'),
    ('Retired', 'Retired'),
        
]


class Asset(models.Model):
    
    asset_type = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    serial_number = models.CharField(max_length=100, unique=True)
    assigned_to = models.CharField(max_length=100, blank=True)
    location = models.CharField(max_length=100, blank=True)
    status = models.CharField(max_length=100, choices= STATUS_CHOICES, default='Available')
    created_at = models.DateTimeField(auto_now_add=True)
    
    
    def _str__(self):
        return f"{self.asset_type}-{self.serial_number}"
    
    
   