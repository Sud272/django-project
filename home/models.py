
from django.db import models

class home(models.Model):                #👉 Creating a table in database
                                         # 👉 Table name = Home
    title = models.CharField(max_length=200)      # create column name titile and string should me in tha 200 characters only example 'welcome'
    image = models.ImageField(upload_to='home_images/')    #means this field stores an image, and the uploaded image will be saved inside the media/home_images/ folder.

    def __str__(self):
        return self.title         #It shows the title instead of a confusing object name.... previous ga manam object create chesevallam but ikkada avasram ledhu u know oops 