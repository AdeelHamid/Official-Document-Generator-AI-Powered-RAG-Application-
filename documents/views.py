from django.shortcuts import render, redirect, get_object_or_404, HttpResponse
from django.contrib.auth.decorators import login_required
from .forms import DocumentForm, ProfileForm, UserRegistrationForm
from .models import Document, Profile
from .gemini_api import generate_document
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import logout
import datetime
from io import BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph
from django.template.loader import get_template
from xhtml2pdf import pisa
from datetime import datetime
from django.utils import timezone  # Import timezone for date handling
from docx import Document as DocxDocument


def home_view(request):
    return render(request, 'documents/home.html')


@login_required
def generate_document_view(request):
    if request.method == 'POST':
        form = DocumentForm(request.POST)
        if form.is_valid():
            document_type = form.cleaned_data['document_type']
            title = form.cleaned_data['title']
            prompt = form.cleaned_data['prompt']
            recipient = form.cleaned_data['recipient']  # Get the "To" field data

            # Generate the content using the Gemini API or another method
            content = generate_document(prompt)

            # Formatting the document based on type
            full_name = request.user.profile.full_name
            date_today = timezone.now().strftime('%B %d, %Y')

            # Format the content based on the document type
            if document_type == 'memo':
                formatted_content = f"""
                MEMORANDUM

                To: {recipient}
                From: {request.user.get_full_name()}
                Date: {datetime.now().strftime('%B %d, %Y')}
                Subject: {title}

                {content}

                Please confirm your attendance.
                """
            elif document_type == 'policy':
                formatted_content = f"""
                POLICY DOCUMENT

                Title: {title}
                Date: {datetime.now().strftime('%B %d, %Y')}
                
                {content}
                """
            elif document_type == 'proposal':
                formatted_content = f"""
                PROPOSAL DOCUMENT

                Title: {title}
                From: {request.user.get_full_name()}
                Date: {datetime.now().strftime('%B %d, %Y')}
                
                {content}
                """
            else:
                formatted_content = content

            # Save the formatted content to the database
            document = Document.objects.create(
                user=request.user,
                document_type=document_type,
                title=title,
                content=formatted_content.strip()  # Strips leading/trailing whitespace
            )

            # Show the generated document on the same page
            return render(request, 'documents/generate_document.html', {
                'form': form,
                'generated_document': formatted_content.strip()
            })

    else:
        form = DocumentForm()
    
    return render(request, 'documents/generate_document.html', {'form': form})


@login_required
def your_documents_view(request):
    documents = Document.objects.filter(user=request.user)
    return render(request, 'documents/your_documents.html', {'documents': documents})


@login_required
def update_profile(request):
    try:
        profile = request.user.profile
    except Profile.DoesNotExist:
        profile = Profile(user=request.user)

    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = ProfileForm(instance=profile)

    return render(request, 'documents/update_profile.html', {'form': form})


# Secure Authentication & Role-Based Access

@login_required
def admin_dashboard_view(request):
    if request.user.profile.role != 'admin':
        return redirect('home')
    # Admin-specific content here
    return render(request, 'documents/admin_dashboard.html')


@login_required
def editor_dashboard_view(request):
    if request.user.profile.role not in ['admin', 'editor']:
        return redirect('home')
    # Editor-specific content here
    return render(request, 'documents/editor_dashboard.html')


@login_required
def viewer_dashboard_view(request):
    # Viewer and all other roles can access this page
    return render(request, 'documents/viewer_dashboard.html')

# User Registration & Authentication
from django.contrib import messages

def register_view(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=password)
            login(request, user)
            messages.success(request, f"Welcome, {username}! Your account has been successfully created.")
            return redirect('home')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = UserRegistrationForm()
    
    return render(request, 'documents/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'documents/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('home')


def view_document1(request, pk):
    document = get_object_or_404(Document, pk=pk, user=request.user)
    return render(request, 'documents/view_document.html', {'document': document})


@login_required
def delete_document(request, pk):
    document = get_object_or_404(Document, pk=pk, user=request.user)
    if request.method == 'POST':
        document.delete()
        return redirect('your_documents')  # Redirect to your documents page after deletion
    
    return render(request, 'documents/confirm_delete.html', {'document': document})


def view_document(request, pk):
    document = get_object_or_404(Document, pk=pk)
    return render(request, 'documents/document_template.html', {
        'title': document.title,
        'content': document.content,
    })


def download_document(request, pk):
    document = get_object_or_404(Document, pk=pk)

    # Render the document content using a template
    template = get_template('documents/document_template.html')
    context = {
        'title': document.title,
        'content': document.content,
    }
    html = template.render(context)

    # Convert HTML to PDF
    buffer = BytesIO()
    pisa_status = pisa.CreatePDF(BytesIO(html.encode('UTF-8')), dest=buffer)
    
    if pisa_status.err:
        return HttpResponse('We had some errors with code %s' % pisa_status.err, status=400)

    # Return the PDF
    buffer.seek(0)
    return HttpResponse(buffer, content_type='application/pdf', headers={
        'Content-Disposition': f'attachment; filename="{document.title}.pdf"'
    })

# download the document in word format
def download_document_as_word(request, pk):
    document = get_object_or_404(Document, pk=pk)
    
    # Create a Word Document
    doc = DocxDocument()
    doc.add_heading(document.title, 0)
    
    # Add the document content with formatting
    for paragraph in document.content.split('\n'):
        doc.add_paragraph(paragraph)

    # Prepare the response
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document')
    response['Content-Disposition'] = f'attachment; filename="{document.title}.docx"'
    
    # Save the document to the response
    doc.save(response)
    
    return response

