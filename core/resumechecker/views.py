from django.shortcuts import render, redirect
from rest_framework.views import APIView
from rest_framework.response import Response
from .serializer import JobDescriptionSerializer, JobDescription, ResumeSerializer, Resume
from .analyzer import process_resume
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required
from .models import Resume, JobDescription
from django.http import HttpResponseNotAllowed
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import logout

# API Views (existing)
class JobDescriptionAPI(APIView):
    def get(self, request):
        querySet = JobDescription.objects.all()
        serializer = JobDescriptionSerializer(querySet, many=True)
        return Response({
            'status' : 'True',
            'data' : serializer.data
        })

class AnalyzerResumeAPI(APIView):
    def post(self, request):
        try:
            data = request.data
            if not data.get('job_description'):
                return Response({
                    'status' : 'False',
                    'message' : 'job_description is required',
                    'data' : {}
                })
            serializer = ResumeSerializer(data=data)
            if not serializer.is_valid():
                return Response({
                        'status' : 'False',
                        'message' : 'errors',
                        'data' : serializer.errors
                    })
            serializer.save()
            _data = serializer.data
            resume_instance = Resume.objects.get(id=_data['id'])
            resume_path = resume_instance.resume.path
            data = process_resume(resume_path,
                                  JobDescription.objects.get(id=data.get('job_description')).job_description)
            return Response({
                        'status' : 'True',
                        'message' : 'resume analyzed',
                        'data' : data
                    })
        except Exception as e:
            return Response({
                'data' : False
            })

# Web frontend view (add this)
@login_required
def analyze(request):
    result = None
    job_descriptions = JobDescription.objects.all()
    if request.method == 'POST':
        resume = request.FILES.get('resume')
        job_description_id = request.POST.get('job_description')
        if resume and job_description_id:
            # Save uploaded file temporarily
            with open('/tmp/resume.pdf', 'wb+') as dest:
                for chunk in resume.chunks():
                    dest.write(chunk)
            job_desc_obj = JobDescription.objects.get(id=job_description_id)
            result = process_resume('/tmp/resume.pdf', job_desc_obj.job_description)
    return render(request, 'index.html', {'result': result, 'job_descriptions': job_descriptions})

@staff_member_required
def analytics(request):
    if request.method != 'GET':
        return HttpResponseNotAllowed(['GET'], 'Method Not Allowed. Please access this page via your browser.')
    resume_count = Resume.objects.count()
    job_count = JobDescription.objects.count()
    return render(request, 'analytics.html', {
        'resume_count': resume_count,
        'job_count': job_count,
    })

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})

def choose_login(request):
    return render(request, 'choose_login.html')

@login_required
def postlogin(request):
    if request.user.is_staff:
        return redirect('admin_dashboard')
    else:
        return redirect('analyze')

@login_required
def admin_dashboard(request):
    if not request.user.is_staff:
        return redirect('analyze')
    return render(request, 'admin_dashboard.html')

def custom_logout(request):
    logout(request)
    return redirect('choose_login')