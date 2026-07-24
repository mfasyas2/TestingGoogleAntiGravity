from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone

# Create your views here.
from .models import Notes

def default(request):
    # Mengambil semua catatan, nantinya bisa difilter berdasarkan request.user
    notes_list = Notes.objects.all().order_by('-pub_date')
    context = {
        'notes_list': notes_list,
    }
    return render(request, "appsNotes/default.html", context)

def detailnote(request, note_id):
    note_spesifik = get_object_or_404(Notes, id=note_id)

    if request.method == "POST":
        note_spesifik.title = request.POST.get('title', note_spesifik.title)
        note_spesifik.subtitle = request.POST.get('subtitle', note_spesifik.subtitle)
        note_spesifik.content = request.POST.get('content', note_spesifik.content)
        note_spesifik.updated_at = timezone.now()
        note_spesifik.save()
        return redirect('detailnote', note_id=note_id)

    context = {
        'note': note_spesifik,
    }

    return render(request, "appsNotes/detail.html", context)

def modifynote(request, note_id):
    # Mengalihkan pengguna langsung ke halaman detail catatan dengan mode edit aktif
    return redirect(f"/appsNotes/{note_id}/detailnote?edit=true")
