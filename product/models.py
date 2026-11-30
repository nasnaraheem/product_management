from django.db import models
from accounts.models import User

# Create your models here.
class Product(models.Model):
    product_name=models.CharField(max_length=200)
    product_code=models.CharField(max_length=200,unique=True,null=True)
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True)
    CATEGORY_CHOICES=(
        ("cloath","cloath"),
        ("food","food"),
        ("greocery","greocery"),
        ("electronics","electronics"),
        ("cosmetics","cosemetics"),
        ("furniture","furniture"),
        ("other","other")
     )
    category=models.CharField(max_length=100,choices=CATEGORY_CHOICES,default="other")
    price=models.DecimalField(max_digits=6,decimal_places=2)
    stock_quantity=models.CharField(max_length=100,null=True)
    image=models.ImageField(null=True)

    def __str__(self):
        return self.product_name


from django.db.models.signals import post_delete

def print_product_delete_message(sender,instance,**kwargs):
    
    print("product is deleted")

post_delete.connect(print_product_delete_message,sender=Product)



  
