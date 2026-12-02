
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Avg, Count, Prefetch, Exists, OuterRef, Value, BooleanField
from .models import PastQuestion, University, Rating
from django.contrib.auth.decorators import login_required
from .forms import PastQuestionForm, RatingForm



def question_list(request):
    questions = PastQuestion.objects.select_related(
        'university', 'uploaded_by'
    ).annotate(
    average_rating=Avg('ratings__score'),
    total_ratings=Count('ratings'),
    has_user_rated=Exists(
        Rating.objects.filter(
            past_question=OuterRef('pk'),
            student=request.user
        )
    ) if request.user.is_authenticated else Value(
        False, output_field=BooleanField()
    )
    ).prefetch_related(
    Prefetch(
        'ratings',
        queryset=Rating.objects.select_related('student').order_by('-created_at')
    )
).order_by('-uploaded_at')

    universities = University.objects.all().order_by('name')

    search_query = request.GET.get('q', '').strip()
    university_id = request.GET.get('university', '')
    level = request.GET.get('level', '')
    semester = request.GET.get('semester', '')

    if search_query:
        questions = questions.filter(
            course_code__icontains=search_query
        )

    if university_id:
        questions = questions.filter(university_id=university_id)

    if level:
        questions = questions.filter(level=level)

    if semester:
        questions = questions.filter(semester=semester)

    return render(
        request,
        'repository/question_list.html',
        {
            'questions': questions,
            'universities': universities,
            'search_query': search_query,
            'selected_university': university_id,
            'selected_level': level,
            'selected_semester': semester,
        }
    )
    
@login_required
def upload_question(request):
    if request.method == 'POST':
        form = PastQuestionForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            question = form.save(commit=False)
            question.uploaded_by = request.user
            question.save()

            return redirect('question_list')
    else:
        form = PastQuestionForm()

    return render(
        request,
        'repository/upload_question.html',
        {'form': form}
    ) 
@login_required
def edit_question(request, question_id):
    question = get_object_or_404(
        PastQuestion,
        id=question_id,
        uploaded_by=request.user
    )

    if request.method == 'POST':
        form = PastQuestionForm(
            request.POST,
            request.FILES,
            instance=question
        )

        if form.is_valid():
            form.save()
            return redirect('student_dashboard')

    else:
        form = PastQuestionForm(instance=question)

    return render(
        request,
        'repository/upload_question.html',
        {'form': form, 'question': question}
    )
    
@login_required
def delete_question(request, question_id):
    question = get_object_or_404(
        PastQuestion,
        id=question_id,
        uploaded_by=request.user
    )

    if request.method == 'POST':
        question.delete()
        return redirect('student_dashboard')

    return render(
        request,
        'repository/delete_question.html',
        {'question': question}
    )   

@login_required
def student_dashboard(request):
    uploaded_questions = PastQuestion.objects.filter(
        uploaded_by=request.user
    ).select_related(
        'university'
    ).order_by('-uploaded_at')

    return render(
        request,
        'accounts/dashboard.html',
        {
            'uploaded_questions': uploaded_questions,
        }
    )
    

@login_required
def download_question(request, question_id):
    question = get_object_or_404(
        PastQuestion,
        id=question_id
    )

    question.downloads += 1
    question.save(update_fields=['downloads'])

    return redirect(question.file.url)

def trending_questions(request):
        questions = PastQuestion.objects.select_related(
        'university'
    ).order_by('-downloads', '-uploaded_at')
        return render(
        request,
        'repository/trending_questions.html',
        {
            'questions': questions,
        }
    )

@login_required
def rate_question(request, question_id):
    question = get_object_or_404(PastQuestion, id=question_id)
    existing_rating = Rating.objects.filter(
        past_question=question,
        student=request.user
    ).first()

    if request.method == 'POST':
        form = RatingForm(request.POST, instance=existing_rating)

        if form.is_valid():
            rating = form.save(commit=False)
            rating.past_question = question
            rating.student = request.user
            rating.save()

            return redirect('question_list')
    else:
        form = RatingForm(instance=existing_rating)

    return render(
        request,
        'repository/rate_question.html',
        {
            'form': form,
            'question': question,
        }
    )
