from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404, redirect
from datetime import datetime
from django.urls import reverse_lazy
# Create your views here.
from agriApp.forms import CalendarForm
from agriApp.models import Crops, Category, Veg_Horti, Nursery, Gobbar, Animal, Demands, Demands_post
from django.urls import reverse
from django.shortcuts import redirect


# farmers Account
def farmers_account(request):
    veg_posts = Veg_Horti.objects.filter(user=request.user)
    for v in veg_posts:
        print(v.name)
    return render(request,'farms_dashboard.html',{'posts':veg_posts})

def post_detail(request, id):
    # Getting the project object
    project = get_object_or_404(Veg_Horti, id=id)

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

def crops(request):
    print("crops list")
    query = Crops.objects.all()
    return render(request,'crops.html',{'crops':query})

def farmer_dashboard(request):
    print("farmer dashboard")

    return render(request,'farmer_dashboard.html')

# @login_required
def post_vegetable(request):
    print("post vegetables")
    if request.method == "POST":
        crop = request.POST.get('crop')
        acre = request.POST.get('acre')
        choice = request.POST.get('choice')
        if choice is None:
            choice = 'False'

        print("\n",crop,acre,choice,"\n")
        crp = Crops.objects.get(name=crop)
        print(crp)
        current_datetime = datetime.now()
        current_date_time = current_datetime.strftime("%m/%d/%Y")
        print("current date and time = ", current_date_time)
        if not request.user.is_authenticated:
            print("User not Registered please register here..")

            redirect_url = reverse('namma_app:registration')

            return redirect(redirect_url)

        data = Veg_Horti(user=request.user,name=crp,acre=acre,organic=choice,post_date=current_date_time)
        data.save()
        print("saved")
        if choice:
            query = Veg_Horti.objects.filter(organic=True).order_by('-post_date')

            return render(request, 'display_posts.html', {'vd': query, 'type': 'organic'})
        query = Nursery.objects.all().order_by('-post_date')

        return render(request, 'display_posts.html', {'vd': query})
        # return redirect('disp_vegetables')
        # return HttpResponse("success")

    else:
        cat = Category.objects.get(name='vegetables')
        query = Crops.objects.filter(category=cat.id)
        print(query)
        context ={
            "data":query
        }
        for i in query:
            print(i.name,i.category,i.image_path,i.status)
        return render(request,'veg_horti.html',context)



def display_vegetables(request):

    params = request.GET.dict()
    print("\n parms:\n",params)
    if params:
        query = Veg_Horti.objects.all(**params).order_by('-post_date')
    else:
        # query = Veg_Horti.objects.all().select_related('-post_date')
        query = Veg_Horti.objects.all().order_by('-post_date')

    return render(request,'display_posts.html',{'vd':query})

def display_organic_vegetables(request):

    params = request.GET.dict()
    print("\n parms:\n",params)
    if params:
        query = Veg_Horti.objects.all(**params).order_by('-post_date')
    else:
        # query = Veg_Horti.objects.all().select_related('-post_date')
        query = Veg_Horti.objects.filter(organic=True).order_by('-post_date')

    return render(request,'display_posts.html',{'vd':query,'type':'organic'})


# @login_required
def post_horticulture(request):
        print("post Horticulture")
        cat = Category.objects.get(name='horticulture')
        query = Crops.objects.filter(category=cat.id)
        print(query)
        context ={
            "data":query,
            "category":"horticulture"
        }
        for i in query:
            print(i.name,i.category,i.image_path,i.status)
        return render(request,'veg_horti.html',context)

@login_required
def post_nursery(request):
    print("post Nursery")
    if request.method == "POST":
        crop = request.POST.get('crop')
        print("\n",crop,"\n")
        crp = Crops.objects.get(name=crop)
        print(crp)
        current_datetime = datetime.now()
        current_date_time = current_datetime.strftime("%m/%d/%Y")
        print("current date and time = ", current_date_time)

        data = Nursery(user=request.user,name=crp,post_date=current_date_time)
        data.save()
        print("saved")
        query = Nursery.objects.all().order_by('-post_date')

        return render(request, 'display_posts.html', {'vd': query})

    else:
        cat = Category.objects.get(name='Nursery')
        query = Crops.objects.filter(category=cat.id)
        print(query)
        context ={
            "N_data":query,
        }
        for i in query:
            print(i.name,i.category,i.image_path,i.status)
        return render(request,'veg_horti.html',context)

def display_nursery(request):

    params = request.GET.dict()
    print("\n parms:\n",params)
    if params:
        query = Nursery.objects.all(**params).order_by('-post_date')
    else:
        # query = Veg_Horti.objects.all().select_related('-post_date')
        query = Nursery.objects.all().order_by('-post_date')

    return render(request,'display_posts.html',{'vd':query})

@login_required
def post_fertilizer(request):
    print("post Fertilizer")
    if request.method == "POST":
        crop = request.POST.get('crop')
        print("\n",crop,"\n")
        crp = Crops.objects.get(name=crop)
        print(crp)
        current_datetime = datetime.now()
        current_date_time = current_datetime.strftime("%m/%d/%Y")
        print("current date and time = ", current_date_time)

        data = Gobbar(user=request.user,name=crp,post_date=current_date_time)
        data.save()
        print("saved")
        query = Gobbar.objects.all().order_by('-post_date')

        return render(request, 'display_posts.html', {'vd': query})

    else:
        cat = Category.objects.get(name='Fertilizer')
        query = Crops.objects.filter(category=cat.id)
        print(query)
        context ={
            "G_data":query,
        }
        for i in query:
            print(i.name,i.category,i.image_path,i.status)
        return render(request,'veg_horti.html',context)

def display_fertilizer(request):

    params = request.GET.dict()
    print("\n parms:\n",params)
    if params:
        query = Gobbar.objects.all(**params).order_by('-post_date')
    else:
        # query = Veg_Horti.objects.all().select_related('-post_date')
        query = Gobbar.objects.all().order_by('-post_date')

    return render(request,'display_posts.html',{'vd':query})

@login_required
def post_animal(request):
    print("post animal/dairy")
    if request.method == "POST":
        crop = request.POST.get('crop')
        print("\n",crop,"\n")
        crp = Crops.objects.get(name=crop)
        print(crp)
        current_datetime = datetime.now()
        current_date_time = current_datetime.strftime("%m/%d/%Y")
        print("current date and time = ", current_date_time)

        data = Animal(user=request.user,name=crp,post_date=current_date_time)
        data.save()
        print("saved")
        query = Animal.objects.all().order_by('-post_date')

        return render(request, 'display_posts.html', {'vd': query})

    else:
        cat = Category.objects.get(name='Animals')
        query = Crops.objects.filter(category=cat.id)
        print(query)
        context ={
            "A_data":query,
        }
        for i in query:
            print(i.name,i.category,i.image_path,i.status)
        return render(request,'veg_horti.html',context)

def display_animal(request):

    params = request.GET.dict()
    print("\n parms:\n",params)
    if params:
        query = Animal.objects.all(**params).order_by('-post_date')
    else:
        # query = Veg_Horti.objects.all().select_related('-post_date')
        query = Animal.objects.all().order_by('-post_date')

    return render(request,'display_posts.html',{'vd':query})

# @login_required
def post_demands(request):
    print("post demands")
    if request.method == "POST":
        demand = request.POST.get('demand')
        qty = request.POST.get('qty')
        demand = Demands.objects.get(name=demand)
        print(demand)
        current_datetime = datetime.now()
        current_date_time = current_datetime.strftime("%m/%d/%Y")
        print("current date and time = ", current_date_time)
        if not request.user.is_authenticated:
            print("User not Registered please register here..")

            redirect_url = reverse('namma_app:registration')

            return redirect(redirect_url)

        data = Demands_post(user=request.user,name=demand,qty=qty,post_date=current_date_time)
        data.save()
        print("saved")
        return redirect('agriApp:dashboard')
        # return HttpResponse("success")

    else:
        # cat = Category.objects.get(name='vegetables')
        # query = Crops.objects.filter(category=cat.id)
        query = Demands.objects.all()
        print(query)
        context ={
            "data":query
        }
        return render(request,'demands.html',context)

def display_demands(request):

    params = request.GET.dict()
    print("\n parms:\n",params)
    if params:
        query = Demands_post.objects.all(**params).order_by('-post_date')
    else:
        # query = Veg_Horti.objects.all().select_related('-post_date')
        query = Demands_post.objects.all().order_by('-post_date')

    return render(request,'display_posts.html',{'vd':query})




def demo(request):
    print("hi")
    return HttpResponse("hello")

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
# from .models import Crops, Category

class CropByCategoryAPI(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, category_name):

        try:
            category = Category.objects.get(name=category_name)
        except Category.DoesNotExist:
            return Response({"error": "Category not found"}, status=404)

        crops = Crops.objects.filter(category=category)

        data = []

        for crop in crops:
            data.append({
                "id": crop.id,
                "name": crop.name,
                "category": crop.category.name,
                "image": crop.image_path.url if crop.image_path else None,
                "status": crop.get_status_display()
            })

        return Response(data)

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
# from .models import Veg_Horti
from agriApp.serializers import VegHortiSerializer, AnimalSerializer, GobbarSerializer, NurserySerializer


class VegHortiListAPI(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        query = Veg_Horti.objects.all().order_by('-post_date')

        data = []

        for i in query:
            print(i.id, i.name, i.user.first_name, i.user.mobile_number,
                  i.user.village, i.name.image_path, i.post_date)

            data.append({
                "id": i.id,
                "crop_name": i.name.name,
                "crop_image": i.name.image_path.url if i.name.image_path else None,
                "user_mobile": i.user.mobile_number,
                "user_name": i.user.first_name,
                "village": i.user.village,
                "acre": i.acre,
                "organic": i.organic,
                "post_date": i.post_date
            })

        return Response(data)



class VegHortiCreateAPI(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = VegHortiSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data)

        return Response(serializer.errors)

class AnimalListAPI(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        query = Animal.objects.all().order_by('-post_date')

        data = []

        for i in query:
            print(i.id, i.name, i.user.first_name, i.user.mobile_number,
                  i.user.village, i.name.image_path, i.post_date)

            data.append({
                "id": i.id,
                "crop_name": i.name.name,
                "crop_image": i.name.image_path.url if i.name.image_path else None,
                "user_mobile": i.user.mobile_number,
                "user_name": i.user.first_name,
                "village": i.user.village,
                "post_date": i.post_date
            })

        return Response(data)




class AnimalCreateAPI(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = AnimalSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data)

        return Response(serializer.errors)


class NurseryListAPI(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        query = Nursery.objects.all().order_by('-post_date')

        data = []

        for i in query:
            print(i.id, i.name, i.user.first_name, i.user.mobile_number,
                  i.user.village, i.name.image_path, i.post_date)

            data.append({
                "id": i.id,
                "crop_name": i.name.name,
                "crop_image": i.name.image_path.url if i.name.image_path else None,
                "user_mobile": i.user.mobile_number,
                "user_name": i.user.first_name,
                "village": i.user.village,
                "post_date": i.post_date
            })

        return Response(data)




class NurseryCreateAPI(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = NurserySerializer(data=request.data)

        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data)

        return Response(serializer.errors)

class GobbarListAPI(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        query = Gobbar.objects.all().order_by('-post_date')

        data = []

        for i in query:
            print(i.id, i.name, i.user.first_name, i.user.mobile_number,
                  i.user.village, i.name.image_path, i.post_date)

            data.append({
                "id": i.id,
                "crop_name": i.name.name,
                "crop_image": i.name.image_path.url if i.name.image_path else None,
                "user_mobile": i.user.mobile_number,
                "user_name": i.user.first_name,
                "village": i.user.village,
                "post_date": i.post_date
            })

        return Response(data)




class GobbarCreateAPI(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = GobbarSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data)

        return Response(serializer.errors)







