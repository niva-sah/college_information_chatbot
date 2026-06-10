from django.db import models

class StudentLife(models.Model):
    title = models.CharField(max_length=200)
    description1 = models.TextField()
    description2 = models.TextField()
    image = models.ImageField(upload_to='student_life/')

    def __str__(self):
        return self.title


# app/models.py


   
class AdmissionInfo(models.Model):
    image = models.ImageField(upload_to='admission_images/')
    description = models.TextField()
    def __str__(self):
        return "Admission Info" 




class Notice(models.Model):
    image = models.ImageField(upload_to='notice_images/', null=True, blank=True)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    upload_date = models.DateField(auto_now_add=True)
    file = models.FileField(upload_to='notices/', blank=True, null=True)

    def __str__(self):
        return self.title

class Event(models.Model):
    title = models.CharField(max_length=255)
    details = models.TextField(blank=True, null=True) 
    date = models.DateField()
    file = models.FileField(upload_to='event_files/', blank=True, null=True) 
    image = models.ImageField(upload_to='event_images/', blank=True, null=True)
    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-date'] 
    

    
    




class ArchiModel(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='archi/')

    def __str__(self):
        return self.title

class Faculty(models.Model):
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    image = models.ImageField(upload_to='faculty/')

    def __str__(self):
        return self.name


class CivilModel(models.Model):
    description = models.TextField()
    image = models.ImageField(upload_to='civil/')

    def __str__(self):
        return self.description[:50] 


         

class Facultyc(models.Model):
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    image = models.ImageField(upload_to='facultyc/')

    def __str__(self):
        return self.name


        
class CivilruralModel(models.Model):
    description = models.TextField()
    image = models.ImageField(upload_to='civilrural/')

    def __str__(self):
        return self.description[:50] 


         

class Facultycr(models.Model):
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    image = models.ImageField(upload_to='facultycr/')

    def __str__(self):
        return self.name

          
class CseModel(models.Model):
    description = models.TextField()
    image = models.ImageField(upload_to='cse/')

    def __str__(self):
        return self.description[:50] 

class Facultycse(models.Model):
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    image = models.ImageField(upload_to='facultycse/')

    def __str__(self):
        return self.name


             
class EeeModel(models.Model):
    description = models.TextField()
    image = models.ImageField(upload_to='eee/')

    def __str__(self):
        return self.description[:50] 

class Facultyeee(models.Model):
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    image = models.ImageField(upload_to='facultyeee/')

    def __str__(self):
        return self.name



               
class EceModel(models.Model):
    description = models.TextField()
    image = models.ImageField(upload_to='ece/')

    def __str__(self):
        return self.description[:50] 

class Facultyece(models.Model):
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    image = models.ImageField(upload_to='facultyece/')

    def __str__(self):
        return self.name



               
class HumanitiesModel(models.Model):
    description = models.TextField()
    image = models.ImageField(upload_to='humanities/')

    def __str__(self):
        return self.description[:50] 

class Facultyhumanities(models.Model):
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    image = models.ImageField(upload_to='facultyhumanities/')

    def __str__(self):
        return self.name



        
               
class CommitteModel(models.Model):
    description = models.TextField()
    image = models.ImageField(upload_to='committe/')

    def __str__(self):
        return self.description[:50] 

class Facultycommitte(models.Model):
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    image = models.ImageField(upload_to='facultycommitte/')

    def __str__(self):
        return self.name







class Architecture(models.Model):
    link = models.URLField("Architecture Link", max_length=500, blank=True, null=True)

    def __str__(self):
        return self.link or "Architecture Link"


        
class Civil(models.Model):
    link = models.URLField("Civil Link", max_length=500, blank=True, null=True)

    def __str__(self):
        return self.link or "Civil Link"


            
class Civilrural(models.Model):
    link = models.URLField("Civilrural Link", max_length=500, blank=True, null=True)

    def __str__(self):
        return self.link or "Civilrural Link"

class Computer(models.Model):
    link = models.URLField("Computer Link", max_length=500, blank=True, null=True)

    def __str__(self):
        return self.link or "Computer Link"



class Electronic(models.Model):
    link = models.URLField("Electronic Result Link", max_length=500, blank=True, null=True)

    def __str__(self):
        return self.link or "Electronic Result Link"



class Electrical(models.Model):
    link = models.URLField("Electrical Result Link", max_length=500, blank=True, null=True)

    def __str__(self):
        return self.link or "Electrical Result Link"


      

class Civildh(models.Model):
    link = models.URLField("Civil Dh Result Link", max_length=500, blank=True, null=True)

    def __str__(self):
        return self.link or "Civil Dh Result Link"




