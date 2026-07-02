from django.db import models
from django.core.validators import MinLengthValidator
from django.core.exceptions import ValidationError

class Author(models.Model):
    first_name=models.CharField(max_length=60)
    last_name=models.CharField(max_length=60)
    email=models.EmailField(max_length=254)
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    

class Tag(models.Model):
    caption=models.CharField(max_length=20)
    
    def __str__(self):
        return self.caption
    
    
class Posts(models.Model):
    title=models.CharField(max_length=50)
    excerpt=models.CharField(max_length=70)
    # image=models.CharField(max_length=50)
    image=models.ImageField(upload_to="images",)
    date=models.DateField(auto_now=True, auto_now_add=False)
    slug=models.SlugField(unique=True,db_index=True)
    content=models.TextField(validators=[MinLengthValidator(10)])
    author=models.ForeignKey(Author,on_delete=models.SET_NULL,null=True,related_name="posts")
    tags=models.ManyToManyField(Tag)
    

    def clean(self):
        super().clean()

        if self.image and self.image.size > 9 * 1024 * 1024:
            raise ValidationError({
                "image": "Image must be below 9 MB."
            })
    
    
class comments(models.Model):
    post=models.ForeignKey(Posts,on_delete=models.CASCADE,null=True,related_name="usercomments")
    commenter_name=models.CharField(max_length=50)
    comment=models.TextField()