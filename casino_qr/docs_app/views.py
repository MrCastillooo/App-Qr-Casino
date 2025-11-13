from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, FileResponse, HttpResponseForbidden
from django.urls import reverse
from .models import Documento, Pozo # <-- AÑADIR 'Pozo'
from .forms import PozoForm         # <-- AÑADIR 'PozoForm'
import qrcode
import io

def document_list(request):
    """
    Muestra la lista de documentos y sus QR.
    Esta es tu "interfaz para ordenar".
    """
    documentos = Documento.objects.all()
    base_url = request.build_absolute_uri('/')
    context = {
        'documentos': documentos,
        'base_url': base_url
    }
    return render(request, 'docs_app/document_list.html', context)

def password_prompt(request, pk):
    """
    Página a la que lleva el QR. Pide la contraseña.
    ¡CON LÍMITE DE 4 INTENTOS!
    """
    documento = get_object_or_404(Documento, pk=pk)
    
    # --- Lógica de bloqueo ---
    MAX_ATTEMPTS = 4
    session_key_attempts = f'doc_{pk}_attempts'
    attempts = request.session.get(session_key_attempts, 0)
    locked = attempts >= MAX_ATTEMPTS
    error = None
    # -------------------------

    if locked:
        error = 'Has superado el límite de 4 intentos. Acceso bloqueado.'
    
    elif request.method == 'POST':
        password_ingresada = request.POST.get('password')
        
        if password_ingresada == documento.password:
            # ¡Contraseña correcta!
            request.session[f'doc_{pk}_unlocked'] = True
            
            if session_key_attempts in request.session:
                del request.session[session_key_attempts]
                
            return redirect('serve_pdf', pk=pk)
        
        else:
            # ¡Contraseña incorrecta!
            attempts += 1
            request.session[session_key_attempts] = attempts
            
            if attempts >= MAX_ATTEMPTS:
                locked = True
                error = 'Cuarto intento fallido. Has sido bloqueado.'
            else:
                remaining = MAX_ATTEMPTS - attempts
                error = f'Contraseña incorrecta. Te quedan {remaining} intento(s).'

    return render(request, 'docs_app/password_prompt.html', {
        'documento': documento,
        'error': error,
        'locked': locked
    })

def serve_pdf(request, pk):
    """
    Esta vista SIRVE el archivo PDF, pero solo si el usuario
    ha puesto la contraseña correcta en esta sesión.
    """
    if not request.session.get(f'doc_{pk}_unlocked'):
        return HttpResponseForbidden('Acceso denegado. Debes ingresar la contraseña primero.')

    documento = get_object_or_404(Documento, pk=pk)
    try:
        return FileResponse(documento.pdf.open('rb'), content_type='application/pdf')
    except FileNotFoundError:
        return HttpResponse("Archivo no encontrado.", status=404)


def generate_qr(request, pk):
    """
    Genera una imagen QR y la devuelve como respuesta HTTP.
    """
    documento = get_object_or_404(Documento, pk=pk)
    
    qr_url = request.build_absolute_uri(
        reverse('password_prompt', args=[documento.pk])
    )
    
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(qr_url)
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    
    buffer = io.BytesIO()
    img.save(buffer, format='PNG')
    
    return HttpResponse(buffer.getvalue(), content_type='image/png')

def pozo_list(request):
    """
    Vista para listar todos los pozos.
    """
    pozos = Pozo.objects.all()
    return render(request, 'docs_app/pozo_list.html', {'pozos': pozos})

def pozo_create(request):
    """
    Vista para agregar un nuevo pozo.
    """
    if request.method == 'POST':
        form = PozoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('pozo_list')
    else:
        form = PozoForm()
    
    return render(request, 'docs_app/pozo_form.html', {
        'form': form,
        'titulo': 'Agregar Nuevo Pozo' # Pasamos un título
    })

def pozo_update(request, pk):
    """
    Vista para editar un pozo existente.
    """
    pozo = get_object_or_404(Pozo, pk=pk)
    if request.method == 'POST':
        form = PozoForm(request.POST, instance=pozo)
        if form.is_valid():
            form.save()
            return redirect('pozo_list')
    else:
        form = PozoForm(instance=pozo)
    
    return render(request, 'docs_app/pozo_form.html', {
        'form': form,
        'titulo': 'Editar Pozo' # Pasamos un título
    })

def pozo_delete(request, pk):
    """
    Vista para eliminar un pozo (con confirmación).
    """
    pozo = get_object_or_404(Pozo, pk=pk)
    if request.method == 'POST':
        pozo.delete()
        return redirect('pozo_list')
    
    # Si no es POST, muestra la página de confirmación
    return render(request, 'docs_app/pozo_confirm_delete.html', {'pozo': pozo})