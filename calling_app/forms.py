# forms.py
from django import forms
from .models import Company, ContactPerson, Phone, District, Holding, Call, CallPlan
from .checkers import check_edrpou, check_phone, check_person
from django.utils import timezone




class CompanyForm(forms.ModelForm):
    class Meta:
        model = Company
        fields = ['edrpou', 'name', 'status', 'legal_address', 'region', 'district', 'hectares']
        labels = {
            'edrpou': 'ЄДРПОУ',
            'name': 'Назва компанії',
            'status': 'Статус компанії',
            'legal_address': 'Юридична адреса',
            'region': 'Область',
            'district': 'Район',
            'hectares': 'Площа (га)',
        }
        widgets = {
            'edrpou': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'ЄДРПОУ'}),
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Назва компанії'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
            'legal_address': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Юридична адреса'}),
            'region': forms.Select(attrs={'class': 'form-control'}),
            'district': forms.Select(attrs={'class': 'form-control'}),
            'hectares': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Площа'}),
        }
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Limit the district choices to the instance's selected region.
        if self.instance and self.instance.region:
            self.fields['district'].queryset = District.objects.filter(region=self.instance.region)
        else:
            # Do not offer districts until a region has been selected.
            self.fields['district'].queryset = District.objects.none()

    def clean_edrpou(self):
        edrpou = check_edrpou(self.cleaned_data.get('edrpou'))
        qs = Company.objects.filter(edrpou=edrpou)
        if self.instance.pk:  # Exclude the current company when editing.
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            self.duplicate_found = True
            raise forms.ValidationError("Компанія з таким ЄДРПОУ вже існує")
        return edrpou
        

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactPerson
        fields = ['full_name', 'position']
        labels = {
            'full_name': 'ПІБ',
            'position': 'Посада',
        }
    def clean_full_name(self):
        full_name = self.cleaned_data.get("full_name", "").strip()

        if full_name:  # Normalize non-empty names.
            full_name = check_person(full_name)
        else:
            raise forms.ValidationError("Ім’я контакту не може бути порожнім")
        
        return full_name


class PhoneForm(forms.ModelForm):
    number = forms.CharField(required=False)
    class Meta:
        model = Phone
        fields = ['number', 'status']
    
    def clean_number(self):
        number = self.cleaned_data.get("number")
        if number:  # Normalize non-empty numbers.
            number = check_phone(number)
        else:
            raise forms.ValidationError("Номер телефону не може бути порожнім!!!")
        return number
    
    def validate_unique(self):
        # Skip the model-level uniqueness validation.
        pass
    

class HoldingForm(forms.ModelForm):
    class Meta:
        model = Holding
        fields = ['name']
    
    def validate_unique(self):
        # Skip the model-level uniqueness validation.
        pass


class CallForm(forms.ModelForm):
    class Meta:
        model = Call
        fields = ["duration_seconds", "notes", "datetime"]  # Company and phone are set by the view.
        widgets = {
            "datetime": forms.DateTimeInput(
                format="%Y-%m-%d %H:%M",
                attrs={
                    "type": "datetime-local",  # HTML5 date and time input.
                    "class": "form-control",
                },
            ),
        }

    def __init__(self, *args, company=None, phone=None, **kwargs):
        super().__init__(*args, **kwargs)
        self._company = company
        self._phone = phone

    def save(self, commit=True):
        instance = super().save(commit=False)
        if self._phone:
            instance.phone = self._phone
        if commit:
            instance.save()
            if self._company:
                instance.company.set([self._company])  # The company field is a many-to-many relation.
        return instance
    

class PlanCallForm(forms.ModelForm):
    class Meta:
        model = CallPlan
        fields = ["planned_datetime", "notes", "status"]
        widgets = {
            "planned_datetime": forms.DateTimeInput(
                format="%Y-%m-%d %H:%M",
                attrs={
                    "type": "datetime-local",  # HTML5 date and time input.
                    "class": "form-control",
                },
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Match the format submitted by the datetime-local input.
        self.fields["planned_datetime"].input_formats = ["%Y-%m-%d %H:%M"]


