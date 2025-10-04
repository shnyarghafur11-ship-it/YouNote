from django.db import models
from django.contrib.auth.models import AbstractUser
from django.contrib.auth.models import User
from ckeditor.fields import RichTextField


class User(AbstractUser):
    name=models.CharField(max_length=200,null=True)
    email=models.EmailField(unique=True)



class Note(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE) #Delete dependent objects.  A ForeignKey is a one-to-many relationship
    title=models.CharField(max_length=200,blank=True, null=True)
    
    videodLink=models.URLField(blank=True, null=True)
    
    content=RichTextField(blank=True, null=True) ## this gives you headers, colors, etc
    created_at = models.DateTimeField(auto_now_add=True)
    

    def viedoembed(self):  #:self in Python refers to the current object (the specific instance of a class) that is calling the method.
                   # It’s how the object accesses its own data and fields inside the class.
        url=self.videodLink 
        
                          # Get the original YouTube URL saved by the user.
        if not url:  
                    # if it's None or empty string
         return ""

        if "watch?v=" in url:
            return url.replace("watch?v=","embed/")
        
        if "youtu.be/" in url:  # short YouTube link
            video_id = url.split("/")[-1]
            return f"https://www.youtube.com/embed/{video_id}"
        
        else:
            return url
    
            


    def __str__(self):
        return self.title if self.title else "Untitled"
    




  

