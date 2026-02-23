
from django.http import BadHeaderError, HttpResponse
from django.core.mail import send_mail
from django.shortcuts import redirect, render
from .models import Contact
from .forms import ContactForm, ContactForm2, ContactForm3
# Create your views here.
def controleform1(request):
    if request.method == 'POST':
        f = request.POST['firstname']
        l = request.POST['lastname']
        e = request.POST['email']
        m = request.POST['message']
       
        # Create the Contact object
        contact = Contact.objects.create(firstname=f, lastname=l, email=e, message=m)
        #contact=Contact(firstname=f,lastname=l,Email=e,msg=m)

        # contact.save()  # This line is not necessary since create() already saves it

        return HttpResponse('<h2> Data has been submitted </h2>')

    return render(request, "myform1.html")  # Return the form if not a POST request

def controleform2(request):
    if request.method == 'POST':
        contact_form = ContactForm2(request.POST)
        if contact_form.is_valid():
            # Handle form processing, e.g., save to database or send an email
            # For example:
            # Contact.objects.create(**contact_form.cleaned_data)
            pass  # Replace with actual handling logic
    else:
        contact_form = ContactForm2()
    
    return render(request, 'myform2.html', {'contact_form': contact_form})
def controleform3(request):
    if request.method == 'POST':
        form = ContactForm3(request.POST)
        if form.is_valid():
            form.save()  # Save the contact information to the database
            # Optionally redirect or render a success template
            return render(request, 'success.html')  # Replace with your success template
    else:
        form = ContactForm3()
    
    return render(request, 'myform3.html', {'form': form})
def contactView(request):
    if request.method == 'GET':
        form = ContactForm()
    else:
        form = ContactForm(request.POST)
        if form.is_valid():
            email_list = []
            subject = form.cleaned_data['subject']
            from_email = form.cleaned_data['from_email']
            message = form.cleaned_data['message']
            to_email = form.cleaned_data['to_email']
            email_list.append(to_email)

            try:
                send_mail(subject, message, from_email, email_list)
            except BadHeaderError:
                return HttpResponse('Invalid header found.')
            return redirect('success')
    return render(request, "email.html", {'form': form})

def successView(request):
    return HttpResponse('Success! Thank you for your message.')