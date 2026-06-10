from django.shortcuts import render



from django.shortcuts import render, get_object_or_404
from django.shortcuts import render
from django.http import Http404

from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse, HttpResponseNotAllowed
import json
import pickle
import nltk
from nltk.stem.lancaster import LancasterStemmer
import random
import numpy as np

# Load nltk data
nltk.download('punkt')

# Load trained model and related data including corpus and tags for similarity fallback
with open("chatbot/data.pickle", "rb") as f:
    vectorizer, model, labels, responses, corpus, tags = pickle.load(f)

stemmer = LancasterStemmer()

def preprocess(text):
    tokens = nltk.word_tokenize(text)
    stemmed = [stemmer.stem(w.lower()) for w in tokens]
    return " ".join(stemmed)

# Helper function to process input and generate response
def get_response_from_chatbot(user_input):
    try:
        processed = preprocess(user_input)
        vec = vectorizer.transform([processed])

        if hasattr(model, 'predict_proba'):
            pred_probs = model.predict_proba(vec)[0]
            max_prob = np.max(pred_probs)
            intent_index = np.argmax(pred_probs)
            intent = labels[intent_index]

            # If confidence high enough, return model prediction
            if max_prob > 0.5:
                return random.choice(responses[intent])
            else:
                # similarity fallback
                sims = (vec @ vectorizer.transform(corpus).T).toarray()[0]
                best_match_index = np.argmax(sims)
                best_sim_score = sims[best_match_index]

                if best_sim_score < 0.1:
                    return "Sorry, I didn't understand that. Can you try again?"
                fallback_intent = tags[best_match_index]
                return random.choice(responses[fallback_intent])

        else:
            label = model.predict(vec)[0]
            if label in responses:
                return random.choice(responses[label])
            else:
                return "Sorry, I didn't understand that."

    except Exception as e:
        print(f"[ERROR] In chatbot logic: {str(e)}")
        return "Internal error in chatbot logic."

# API to return bot response for frontend fetch
def get_bot_response(request):
    user_input = request.GET.get('msg')
    if not user_input:
        return JsonResponse({'response': "No input provided."})
    response = get_response_from_chatbot(user_input)
    return JsonResponse({'response': response})

from .models import EeeModel, StudentLife  
# Show chat UI
def index(request):
    student_lifes = StudentLife.objects.all()
    print("Total:", student_lifes.count())  # ← यो confirm line
    return render(request, 'app/index.html', {'student_lifes': student_lifes})





def introduction(request):
    return render(request, 'app/introduction.html')


def founders(request):
    return render(request, 'app/founder.html')


def boards(request):
    return render(request, 'app/board.html')

from .models import CommitteModel, Facultycommitte
def committes(request):
    committe= CommitteModel.objects.first()  # Only 1 architecture object
    faculty_members = Facultycommitte.objects.all()[:18]  # Show only 6 faculty
    return render(request, 'app/committe.html',{
          'committe': committe,
        'faculty_members': faculty_members
    })
    


from .models import ArchiModel, Faculty

def architectures(request):
    archi = ArchiModel.objects.first()  # Only 1 architecture object
    faculty_members = Faculty.objects.all()[:6]  # Show only 6 faculty
    return render(request, 'app/archi.html', {
        'archi': archi,
        'faculty_members': faculty_members
    })






from .models import CivilModel, Facultyc

def civils(request):
    civil = CivilModel.objects.first()
    faculty_members = Facultyc.objects.all()[:6]
    return render(request, 'app/civil.html', {
        'civil': civil,
        'faculty_members': faculty_members
    })


from .models import CivilruralModel, Facultycr
def civilrurals(request):
    civilrural = CivilruralModel.objects.first()
    faculty_members = Facultycr.objects.all()[:6]
    return render(request, 'app/civilrural.html',{
         'civilrural': civilrural,
        'faculty_members': faculty_members
    })
    
from .models import CseModel, Facultycse
def csed(request):
    cse = CseModel.objects.first()
    faculty_members = Facultycse.objects.all()[:6]
    return render(request, 'app/cse.html',{
         'cse': cse,
        'faculty_members': faculty_members
    })



from .models import EceModel, Facultyece
def eced(request):
    ece = EceModel.objects.first()
    faculty_members = Facultyece.objects.all()[:6]

    return render(request, 'app/ece.html',{
        'ece': ece,
        'faculty_members': faculty_members
    })

    

from .models import EeeModel, Facultyeee
def eeed(request):
    eee = EeeModel.objects.first()
    faculty_members = Facultyeee.objects.all()[:6]
    return render(request, 'app/eee.html',{
          'eee': eee,
        'faculty_members': faculty_members
    })

    
from .models import HumanitiesModel, Facultyhumanities
def humanitiess(request):
     humanitiess= HumanitiesModel.objects.first()
     faculty_members = Facultyhumanities.objects.all()[:6]
     return render(request, 'app/humanities.html',{
           'humanities': humanitiess,
        'faculty_members': faculty_members
    })
    





from .models import Architecture

def architecturess(request):
    archi = Architecture.objects.first()  # Only one link चाहिएको छ भने
    return render(request, 'app/architecture.html', {'archi': archi})
 

from .models import Civil
def cvls(request):
    civil = Civil.objects.first()
    return render(request, 'app/cvl.html', {'civil': civil})
from .models import Civilrural
def cvlrurals(request):
    civilrural = Civilrural.objects.first()
    return render(request, 'app/cvlrural.html', {'civilrural': civilrural})


from .models import Computer
def computers(request):
    computer = Computer.objects.first()
    return render(request, 'app/computer.html', {'computer': computer})



from .models import Electronic
def electronics(request):
    electronic = Electronic.objects.first()
    return render(request, 'app/electronic.html', {'electronic': electronic})
    
from .models import Electrical
def electricals(request):
     electrical = Electrical.objects.first()
     return render(request, 'app/electrical.html', {'electrical': electrical})
   
from .models import Civildh
def civildhs(request):
    civildh = Civildh.objects.first()
    return render(request, 'app/civildh.html', {'civildh': civildh})
    


from .models import Event

def programs(request):
    events = Event.objects.all()
    return render(request, 'app/program.html', {'events': events})


from .models import AdmissionInfo
def admission_view(request):
    intro = AdmissionInfo.objects.first()
    return render(request, 'app/admission.html', {'intro': intro})






from .models import Notice

def notice_view(request):
    notices = Notice.objects.all().order_by('-upload_date')
    return render(request, 'app/notice.html', {'notices': notices})

def contact_view(request):
    return render(request, 'app/contact.html')  







from django.shortcuts import render
from .models import StudentLife

def student_life_view(request):
    students = StudentLife.objects.all()
    return render(request, 'student_life.html', {'students': students})


