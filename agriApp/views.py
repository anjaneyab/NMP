from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404
from datetime import datetime
# Create your views here.
from agriApp.forms import CalendarForm
from agriApp.models import Vegetables, Crops, Category

# farmers Account
def farmers_account(request):
    veg_posts = Vegetables.objects.filter(user=request.user)
    for v in veg_posts:
        print(v.name)
    return render(request,'farms_dashboard.html',{'posts':veg_posts})


def post_detail(request, id):
    # Getting the project object
    project = get_object_or_404(Vegetables, id=id)

    # Checking the request method
    # If the request method is GET, then it will return the project detail page
    if request.method == 'GET':
        category_list = Category.objects.filter(project=project)
        return render(request, 'budget/project-detail.html',
                      {'project': project, 'expense_list': project.expenses.all(), 'category_list': category_list})

    # If the request method is POST, then it will create a new expense
    elif request.method == 'POST':
        # Getting the form data and checking if it is valid
        form = ExpenseForm(request.POST)
        if form.is_valid():
            # Getting the form data if it is valid
            title = form.cleaned_data['title']
            amount = form.cleaned_data['amount']
            category_name = form.cleaned_data['category']
            category = get_object_or_404(Category, project=project, name=category_name)

            # Creating the expense object and saving it
            Expense.objects.create(
                project=project,
                title=title,
                amount=amount,
                category=category
            ).save()

    # If the request method is DELETE, then it will delete the expense
    elif request.method == 'DELETE':

        # Getting the expense id from the request body and deleting the expense
        id = json.loads(request.body)['id']
        expense = get_object_or_404(Expense, id=id)
        expense.delete()
        return HttpResponse('')

    # Redirecting to the project detail page
    return HttpResponseRedirect(project_slug)


@login_required
def post_vegetable(request):
    print("post vegetables")
    if request.method == "POST":
        crop = request.POST.get('crop')
        acre = request.POST.get('acre')
        cdate = request.POST.get('cdate')
        hdate = request.POST.get('hdate')
        brand = request.POST.get('brand')

        print("\n",crop,acre,cdate,hdate,brand ,"\n")
        crp = Crops.objects.get(name=crop)
        print(crp)
        current_datetime = datetime.now()
        current_date_time = current_datetime.strftime("%m/%d/%Y")
        print("current date and time = ", current_date_time)

        data = Vegetables(user=request.user, name=crp,acre=acre,cultivated_date=cdate,harvest_date=hdate,brand=brand,post_date=current_date_time)
        data.save()
        return HttpResponse("success")

    else:
        cat = Category.objects.get(name='vegetables')
        query = Crops.objects.filter(category=cat.id)
        print(query)
        form = CalendarForm()
        context ={
            "data":query,
            "form": form
        }
        for i in query:
            print(i.name,i.category,i.image_path,i.status)
        return render(request,'farm_index.html',context)

def display_vegetables(request):

    params = request.GET.dict()
    print("\n parms:\n",params)
    if params:
        query = Vegetables.objects.all(**params)
    else:
        query = Vegetables.objects.all().select_related('user')

    return render(request,'display_veg.html',{'vd':query})



@login_required
def post_horticulture(request):
    print("post horticulture")
    if request.method == "POST":
        crop = request.POST.get('crop')
        acre = request.POST.get('acre')
        cdate = request.POST.get('cdate')
        hdate = request.POST.get('hdate')
        brand = request.POST.get('brand')

        print("\n",crop,acre,cdate,hdate,brand ,"\n")
        crp = Crops.objects.get(name=crop)
        print(crp)

        data = Vegetables(user=request.user, name=crp,acre=acre,cultivated_date=cdate,harvest_date=hdate,brand=brand,post_date='')
        data.save()
        return HttpResponse("success")

    else:
        cat = Category.objects.get(name='vegetables')
        query = Crops.objects.filter(category=cat.id)
        print(query)
        context ={
            "data":query
        }
        for i in query:
            print(i.name,i.category,i.image_path,i.status)
        return render(request,'farm_index.html',context)


def demo(request):
    print("hi")
    return HttpResponse("hello")






