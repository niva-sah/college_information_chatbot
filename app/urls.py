from django.urls import path
from django.conf import settings
from .views import index, get_bot_response
from . import views
from .views import index





urlpatterns = [
    path('', index, name='index'),
    path('get-response/', get_bot_response, name='get_bot_response'),
    path('about/introduction/', views.introduction, name='introduction'),
     path('about/founder/', views.founders, name='founder'),
    path('about/board/', views.boards, name='board'),
    path('about/committe/', views.committes, name='committe'),
     path('department/archi/', views.architectures, name='archi'),

    

     path('department/civil/', views.civils, name='civil'),
     path('department/civilrural/', views.civilrurals, name='civilrural'),
     path('department/cse/', views.csed, name='cse'),
     path('department/ece/', views.eced, name='ece'),
     path('department/eee/', views.eeed, name='eee'),
    path('department/humanities/', views.humanitiess, name='humanities'),
    path('result/architecture/', views.architecturess, name='architecture'),
    path('result/cvl/', views.cvls, name='cvl'),
    path('result/cvlrural/', views.cvlrurals, name='cvlrural'),
    path('result/computer/', views.computers, name='computer'),
    path('result/electronic/', views.electronics, name='electronic'),
    path('result/electrical/', views.electricals, name='electrical'),
    path('result/civildh/', views.civildhs, name='civildh'),
     path('program/', views.programs, name='program'),
      path('notice/', views.notice_view, name='notice'),
    
    path('admission/', views.admission_view, name='admission'),
    path('contact/', views.contact_view, name='contact'),
     path('student-life/index', views.student_life_view, name='student_life'),
     



]
from django.conf.urls.static import static

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


