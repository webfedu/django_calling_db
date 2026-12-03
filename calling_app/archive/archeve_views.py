from django.shortcuts import render, redirect, get_object_or_404
from ..forms import CompanyForm, ContactForm, PhoneForm
from ..models import District, Company, Region, ContactPerson, Phone
from ..checkers import check_edrpou, check_area, check_phone, check_person


def mainpage(request):
    """
    Render the home page with its header and menu.
    """
    return render(request, "calling_app/base.html")


def homepage(request):
    """
    Render the home page with its header and menu.
    """
    return render(request, "calling_app/home.html")


def set_company(edrpou, name, address, region_id, district_id, area):
    edrpou = check_edrpou(edrpou)
    area = check_area(area)
    
    company, created = Company.objects.update_or_create(
    edrpou=edrpou,
    defaults={
        "name": name,
        "legal_address": address,
        "region_id": region_id,
        "district_id": district_id,
        "hectares": area,
    })

    return company


def set_phone(number, edrpou, contact_id, status):
    edrpou = check_edrpou(edrpou)
    number = check_phone(number)

    # Find the company by its registration number.
    company = get_object_or_404(Company, edrpou=edrpou)

    phone, created = Phone.objects.update_or_create(
        number=number,
        contact_id=contact_id,
        company=company,   # Associate the phone with the company.
        defaults={
            "number": number,
            "status": status
        }
    )

    return phone


def set_contact(edrpou, full_name, position):
    edrpou = check_edrpou(edrpou)
    company = get_object_or_404(Company, edrpou=edrpou)
    full_name = check_person

    contact, created = ContactPerson.objects.update_or_create(
        full_name=full_name,
        position=position,
        companies=company,   # Associate the contact with the company.
        defaults={
            "full_name": full_name,
            "position": position,
        }
    )

    return contact


def company_page(request, edrpou):
    # Get the company or return 404.
    company = get_object_or_404(Company, edrpou=edrpou)

    # Holding.
    holding = company.holding

    # Contacts and phones.
    contacts = company.contacts.all()  # ContactPerson
    contact_phones = {c.id: c.phones.all() for c in contacts}  # Map each contact ID to its phones.

    # Calls.
    calls = company.calls.all()  # Related calls.
    planned_calls = company.planned_calls.all()  # Planned calls.

    # Warehouses.
    warehouses = company.warehouses.all()

    # Stock items.
    stock_items = company.stock_items.all()

    context = {
        "company": company,
        "holding": holding,
        "contacts": contacts,
        "contact_phones": contact_phones,
        "calls": calls,
        "planned_calls": planned_calls,
        "warehouses": warehouses,
        "stock_items": stock_items,
    }

    return render(request, "calling_app/company_page.html", context)


    company = get_object_or_404(Company, edrpou=edrpou)

    if request.method == "POST":
        form = CompanyForm(request.POST, instance=company)
        if form.is_valid():
            form.save()
            return redirect('company_page', edrpou=company.edrpou)
    else:
        form = CompanyForm(instance=company)

    # Always return the rendered response.
    return render(request, "calling_app/add_company.html", {"form": form, "company": company})


def add_or_edit_company(request, edrpou=None):
    message = ''
    company = get_object_or_404(Company, edrpou=edrpou) if edrpou else None
    if company:
        message = f"Компанія з ЕДРПОУ {edrpou} вже існує. Внести зміни?"

    if request.method == "POST":
        form = CompanyForm(request.POST, instance=company)
        edrpou_post = check_edrpou(request.POST.get("edrpou"))
        name = request.POST.get("name")
        legal_address = request.POST.get("legal_address")
        region_id = request.POST.get("region")
        district_id = request.POST.get("district")
        hectares = check_area(request.POST.get("hectares"))

        # Check whether another company has this registration number.
        exists = Company.objects.filter(edrpou=edrpou_post).exclude(pk=company.pk if company else None).exists()

        if exists:
            # A duplicate exists, but the user has not confirmed the action yet.
            if "update" in request.POST:
                company = set_company(edrpou_post, name, legal_address, region_id, district_id, hectares)
                return redirect("home")
            elif "cancel" in request.POST:
                return redirect("home")
            elif "lookat" in request.POST:
                return redirect("company_page", edrpou=edrpou_post)
            else:
                # Keep the form populated with the submitted data.
                form = CompanyForm(request.POST, instance=company)
            message = f"Компанія з ЕДРПОУ {edrpou_post} вже існує. Внести зміни?"
        else:
            # No duplicate exists.
            if form.is_valid():
                company = set_company(edrpou_post, name, legal_address, region_id, district_id, hectares)
                return redirect("home")
            else:
                message = "Форма невалідна"

    else:
        # For GET requests, populate the edit form or show a blank create form.
        form = CompanyForm(instance=company)

    return render(
        request,
        "calling_app/add_company.html",
        {
            "form": form,
            "message": message,
            "company": company
        }
    )




def edit_contact(request, company_edrpou, contact_id=None):
    company = get_object_or_404(Company, edrpou=company_edrpou)  # Retrieve the company.
    contact = get_object_or_404(ContactPerson, id=contact_id, companies=company) if contact_id else None
    
    cform = ContactForm(request.POST or None, instance=contact)

    formlist = []
    if contact:
        phones = contact.phones.all()
        for phone in phones:
            formlist.append(PhoneForm(request.POST or None, instance=phone))
    # Form for a new phone.
    formlist.append(PhoneForm(request.POST or None))

    if request.method == "POST":
        exists = ContactPerson.objects.filter(contact_id=contact_id).exclude(pk=contact.pk if contact else None).exists()
        
        if exists:
            contact = set_contact()
            # Save the phones and associate them with the contact and company.
            for f in formlist:
                phone = f.save(commit=False)
                if phone.number:  # Skip empty phone numbers.
                    phone.contact = contact
                    phone.companies = company
                    phone.save()
        else:
        # No duplicate exists.
            if cform.is_valid():
                contact = set_contact()
                return redirect("company_page", company_edrpou)
            else:
                message = "Форма контакут невалідна"
            return redirect("company_page", company_edrpou)  # Redirect to the company page.

    context = {
        "cform": cform,
        "formlist": formlist,
        "company": company,
    }
    return render(request, "calling_app/edit_contact.html", context)


# if search:
    #     q = Q(name__icontains=search) | Q(edrpou__icontains=search) | Q(legal_address__icontains=search)
    #     q |= Q(contacts__full_name__icontains=search) | Q(contacts__position__icontains=search)
    #     q |= Q(phones__number__icontains=search) | Q(phones__status__icontains=search)
    #     q |= Q(emails__email__icontains=search)
    #     q |= Q(owned_warehouses__capacity_tons__icontains=search) | Q(owned_warehouses__transport_type__icontains=search)
    #     q |= Q(used_warehouses__capacity_tons__icontains=search) | Q(used_warehouses__transport_type__icontains=search)
    #     q |= Q(stock_items__crop__name__icontains=search) | Q(stock_items__quantity__icontains=search)
    #     qs = qs.filter(q).distinct()