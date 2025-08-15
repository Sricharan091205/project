from django import forms
from .models import Contact, Appointment
from django.utils import timezone
from datetime import datetime, timedelta

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'email', 'phone', 'company', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your Name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'your.email@example.com'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your Phone Number'
            }),
            'company': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your Company (Optional)'
            }),
            'subject': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Subject'
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Your message...'
            }),
        }

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['appointment_type', 'location', 'scheduled_date', 'scheduled_time', 'duration', 'notes']
        widgets = {
            'appointment_type': forms.Select(attrs={
                'class': 'form-control'
            }),
            'location': forms.Select(attrs={
                'class': 'form-control'
            }),
            'scheduled_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date',
                'min': timezone.now().date().isoformat()
            }),
            'scheduled_time': forms.TimeInput(attrs={
                'class': 'form-control',
                'type': 'time'
            }),
            'duration': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 15,
                'max': 120,
                'step': 15
            }),
            'notes': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Any special requirements or notes...'
            }),
        }

    def clean_scheduled_date(self):
        date = self.cleaned_data.get('scheduled_date')
        if date and date < timezone.now().date():
            raise forms.ValidationError("Appointment date cannot be in the past.")
        return date

    def clean_scheduled_time(self):
        time = self.cleaned_data.get('scheduled_time')
        if time:
            # Check if time is within business hours (9 AM to 5 PM)
            if time < datetime.strptime('09:00', '%H:%M').time() or \
               time > datetime.strptime('17:00', '%H:%M').time():
                raise forms.ValidationError("Appointments are available between 9 AM and 5 PM.")
        return time

    def clean(self):
        cleaned_data = super().clean()
        date = cleaned_data.get('scheduled_date')
        time = cleaned_data.get('scheduled_time')
        
        if date and time:
            # Check if the appointment time is not in the past
            appointment_datetime = timezone.make_aware(
                datetime.combine(date, time)
            )
            if appointment_datetime < timezone.now():
                raise forms.ValidationError("Appointment time cannot be in the past.")
        
        return cleaned_data
