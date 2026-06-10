from django.contrib import admin
from .models import StudentLife

@admin.register(StudentLife)
class StudentLifeAdmin(admin.ModelAdmin):
    list_display = ('title', 'image', 'description1', 'description2')


# app/admin.py







from django.contrib import admin
from .models import AdmissionInfo

admin.site.register(AdmissionInfo)



from .models import Notice

class NoticeAdmin(admin.ModelAdmin):
    list_display = ('title', 'upload_date')
    search_fields = ('title',)

admin.site.register(Notice, NoticeAdmin)




from .models import Event

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'date', 'details', 'file')
    search_fields = ('title', 'details')
    list_filter = ('date',)




from .models import ArchiModel, Faculty

@admin.register(ArchiModel)
class ArchiModelAdmin(admin.ModelAdmin):
    list_display = ('title',)

@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = ('name', 'position')


    
from .models import CivilModel, Facultyc

@admin.register(CivilModel)
class CivilModelAdmin(admin.ModelAdmin):
    list_display = ('description',)  

@admin.register(Facultyc)
class FacultycAdmin(admin.ModelAdmin):
    list_display = ('name', 'position')

from .models import CivilruralModel, Facultycr

@admin.register(CivilruralModel)
class CivilruralModelAdmin(admin.ModelAdmin):
    list_display = ('description',)

@admin.register(Facultycr)
class FacultycrAdmin(admin.ModelAdmin):
    list_display = ('name', 'position')


    
from .models import CseModel, Facultycse

@admin.register(CseModel)
class CseModelAdmin(admin.ModelAdmin):
    list_display = ('description',)

@admin.register(Facultycse)
class FacultycesAdmin(admin.ModelAdmin):
    list_display = ('name', 'position')



        
from .models import EeeModel, Facultyeee

@admin.register(EeeModel)
class EeeModelAdmin(admin.ModelAdmin):
    list_display = ('description',)

@admin.register(Facultyeee)
class FacultyeeeAdmin(admin.ModelAdmin):
    list_display = ('name', 'position')


    
        
from .models import EceModel, Facultyece

@admin.register(EceModel)
class EceModelAdmin(admin.ModelAdmin):
    list_display = ('description',)

@admin.register(Facultyece)
class FacultyeceAdmin(admin.ModelAdmin):
    list_display = ('name', 'position')


         
from .models import HumanitiesModel, Facultyhumanities

@admin.register(HumanitiesModel)
class HumanitiesModelAdmin(admin.ModelAdmin):
    list_display = ('description',)

@admin.register(Facultyhumanities)
class FacultyhumanitiesAdmin(admin.ModelAdmin):
    list_display = ('name', 'position')


          
from .models import CommitteModel, Facultycommitte

@admin.register(CommitteModel)
class CommitteModelAdmin(admin.ModelAdmin):
    list_display = ('description',)

@admin.register(Facultycommitte)
class FacultycommitteAdmin(admin.ModelAdmin):
    list_display = ('name', 'position')


   
from .models import Architecture

@admin.register(Architecture)
class ArchitectureAdmin(admin.ModelAdmin):
    list_display = ('id', 'link')


    
from .models import Civil

@admin.register(Civil)
class CivilAdmin(admin.ModelAdmin):
    list_display = ('id', 'link')


       
from .models import Civilrural

@admin.register(Civilrural)
class CivilturalAdmin(admin.ModelAdmin):
    list_display = ('id', 'link')

from .models import Computer
@admin.register(Computer)
class ComputerAdmin(admin.ModelAdmin):
    list_display = ('id', 'link')


from .models import Electronic

@admin.register(Electronic)
class ElectronicAdmin(admin.ModelAdmin):
    list_display = ('id', 'link')


    
from .models import Electrical

@admin.register(Electrical)
class ElectricalAdmin(admin.ModelAdmin):
    list_display = ('id', 'link')

    from django.contrib import admin
from .models import Civildh

@admin.register(Civildh)
class CivildhAdmin(admin.ModelAdmin):
    list_display = ('id', 'link')



