
#importing necessary django modules for model creation 
from django.db import models
from PIL import Image #importing python imaging library
import os

# Create your models here
#creating custom model for the item that represents each photo allbum
class Item(models.Model):
    #Title for the item (pHOTO Album)
    title = models.CharField(max_length=100) #A title of the album
    description = models.TextField()#a description of the album (optional)
      
    def __str__(self):
        return self.title() # display the the title of the album in the admin panel

#creating a custom model for the photo ,which represents an image in the gallery 
class Photo(models.Model):
    #the item each photo bellongs to 
    item = models.ForeignKey(Item,on_delete=models.CASCADE,related_name="photos")#foreign key to item 
    #a description fr each photo 
    description =models.TextField(blank=True,null=True)#Optional description for each photo
    def __str__(self):
        return f"Photo for{self.item.title}"#display the item titlre in the admin  panel
#a method to generate a thumbnail ffor the photo
def thumbnail(self):
    #opening image file using pillow 
    img =Image.open(self.image)
    # Resize the image to create a thumbnail (200x200 pixels in this case)
    img.thumbnail((200,200))
    # Save the thumbnail to a temporary file (you can also store it in a separate location)
    thumbnail_path = self.image.path.replace('photos/', 'photos/thumbnails/')

    # Make sure the 'thumbnails' folder exists
    if not os.path.exists(os.path.dirname(thumbnail_path)):
        os.makedirs(os.path.dirname(thumbnail_path))
    return self.Image.ur  # Return the URL of the image (you can extend this to return a thumbnail version)

    img.save(thumbnail_path)  # Save the thumbnail image
    # Return the URL of the thumbnail image for use in templates or views
    return thumbnail_path.replace('photos/', '/media/photos/')