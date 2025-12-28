from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def live_view_page(request):
    return render(request, 'camera/live.html')
