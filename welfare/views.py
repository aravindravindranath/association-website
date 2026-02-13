from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import WelfareProgram, WelfareRequest


def program_list(request):
    programs = WelfareProgram.objects.filter(is_active=True)
    return render(request, 'welfare/programs.html', {'programs': programs})


@login_required
def apply_for_program(request, program_id):
    program = get_object_or_404(WelfareProgram, pk=program_id, is_active=True)
    
    if request.method == 'POST':
        reason = request.POST.get('reason')
        supporting_docs = request.FILES.get('supporting_documents')
        
        WelfareRequest.objects.create(
            program=program,
            member=request.user,
            reason=reason,
            supporting_documents=supporting_docs
        )
        
        messages.success(request, 'Your application has been submitted successfully.')
        return redirect('welfare:my_requests')
    
    return render(request, 'welfare/apply.html', {'program': program})


@login_required
def my_requests(request):
    requests = WelfareRequest.objects.filter(member=request.user)
    return render(request, 'welfare/my_requests.html', {'requests': requests})
