from django.contrib.auth import login
from django.contrib.auth import authenticate, login
from django.http import HttpResponse
from django.shortcuts import render
import pandas as pd
from django.urls import reverse
from django.shortcuts import redirect

from namma_app.models import CustomUser

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken

from namma_app.serializers import AndroidRegisterSerializer

df = pd.read_excel('static/villages.xlsx')
# Create your views here.
def load_district(request):



    # Read the CSV file into a DataFrame
    # df = pd.read_csv('static/villages.csv')
    # df = pd.read_excel('static/villages.xlsx')

    # Access distinct values from a specific column

    distinct_values = df['District Name'].unique()
    print(distinct_values)

    return render(request,'user_registration.html',{"district": distinct_values})

def load_taluku(request):

    district = request.GET.get('state')
    print(district)

    # Access distinct values from a specific column
    # district ='Bagalkote'
    #
    taluku = df[df['District Name'] == district]['Sub-District Name'].unique()
    print(taluku)

    return render(request, 'city.html', {"taluku":taluku})

def load_villages(request):
    # df = pd.read_excel('static/villages.xlsx')

    # Access distinct values from a specific column
    taluku = request.GET.get('city')
    print(taluku)
    # taluku ='Bagalkote'

    villages = df[df['Sub-District Name'] == taluku]['Village Name ']

    return render(request, 'location.html', {"villages": villages})

def UserData(request):
    if request.method=='POST':
        name=request.POST['username']
        mobile = request.POST['mobilenumber']
        state_id = request.POST['states']
        city_id = request.POST['city']
        location_id = request.POST['location']

def registration(request):

    if request.method=='POST':
        name=request.POST['username']
        mobile = request.POST['mobilenumber']
        district = request.POST['states']
        taluku = request.POST['city']
        village = request.POST['location']
        user = CustomUser.objects.filter(mobile_number=mobile).first()
        if user:
            distinct_values = df['District Name'].unique()
            print("mobile already registered")
            return render(request, 'user_registration.html', {'district': distinct_values,'error':'mobile already exists'})
        print("\n userinfo:",name,mobile,district,taluku,village)
        user_info = CustomUser(mobile_number=mobile,first_name=name,district=district,taluku=taluku,village=village)
        user_info.set_password(name)
        user_info.save()
        print("succesfully saved")
        user = authenticate(mobile_number=mobile, password=name)
        login(request, user)
        redirect_url = reverse('agriApp:dashboard')

        return redirect(redirect_url)
        # return render(request,'user_registration.html',{'saved':''})

    else:

        distinct_values = df['District Name'].unique()
        print(distinct_values)
        return render(request,'user_registration.html',{'district':distinct_values})
    
class AndroidRegisterAPI(APIView):

    def post(self, request):

        name = request.data.get("first_name")
        mobile = request.data.get("mobile_number")
        district = request.data.get("district")
        taluku = request.data.get("taluku")
        village = request.data.get("village")
        print("data:",request.data)

        user = CustomUser.objects.filter(mobile_number=mobile).first()

        if user:
            return Response(
                {"error": "mobile already exists"},
                status=status.HTTP_400_BAD_REQUEST
            )

        print("userinfo:", name, mobile, district, taluku, village)

        user = CustomUser(
            mobile_number=mobile,
            first_name=name,
            district=district,
            taluku=taluku,
            village=village
        )

        user.set_password(name)
        user.save()

        user = authenticate(mobile_number=mobile, password=name)

        refresh = RefreshToken.for_user(user)

        return Response({
            "message": "successfully registered",
            "access": str(refresh.access_token),
            "refresh": str(refresh)
        })


def fb_post(request):
    import requests

    page_id = '176677531098436'
    url = "https://graph.facebook.com/"

    url = ''.join([url, page_id])
    url = 'https://www.facebook.com/groups/176677531098436/feed'

    # files = {'full_picture': open(filename, 'rb')}
    access_token = 'Bearer EAAhZArhFrzo8BO9y18IMJqn50afyr6LBlVM7sa6YZA2xtF7NkZC7ZCP59zQiZCBjiXPZBHeECbjSDDWBubWZBoSQRBsEZB7uUmrZAADEX3SwRAdpLhIQ6cZClVeG61vWpgZAm3ss849mXwLWcWE3brYYFdCIY4cpu9WmD17tc4ovW5thJqpT5okezhWYirk3rtejhSMsOTFosz5zIsZC6hfsqnS18PZC26VgZD'
    payload = {
        'message': 'Hi',
        'access_token': access_token
    }
    # <----Using facebook API we are posting your message to the page.
    print("payload", payload)
    r = requests.post(url, data=payload)
    print(r,r.status_code)
    return HttpResponse("success")


def fb(request):

        import requests
        from urllib.parse import urlencode

        # Your Facebook App credentials
        app_id = '678956707532650'
        app_secret = 'bd6d39e33c74972f4ede9896120afcc5'

        # The permissions you need (customize this list)
        permissions = ['email', 'user_posts']

        # Create a login URL
        login_url = f'https://www.facebook.com/v11.0/dialog/oauth?client_id={app_id}&redirect_uri=http://localhost:8000/namma/fb/&scope={",".join(permissions)}'

        print(f"Visit this URL in your web browser: {login_url}")

        # After you visit the URL and grant permissions, you will be redirected to a URL with a code parameter. Copy that URL and paste it below.
        redirect_url = input("Enter the redirect URL with the code parameter: ")

        # Parse the URL to get the code
        code = urlencode(redirect_url.split('?')[1])  # Extract the code from the URL

        # Exchange the code for an access token
        access_token_url = f'https://graph.facebook.com/v11.0/oauth/access_token?client_id={app_id}&redirect_uri=http://localhost:8080&client_secret={app_secret}&{code}'

        response = requests.get(access_token_url)
        access_token_data = response.json()

        if 'access_token' in access_token_data:
            access_token = access_token_data['access_token']
            print(f"Access Token: {access_token}")
        else:
            print("Failed to obtain an access token.")



        # Your user access token and page ID
        user_access_token = access_token
        page_id = '243337522898215'

        # Post data
        post_data = {
            'message': 'I AM HERE.',
        }

        # API endpoint
        url = f'https://graph.facebook.com/{page_id}/feed'

        # Include the access token in the request headers
        headers = {
            'Authorization': f'Bearer {user_access_token}',
        }

        # Make the API request
        response = requests.post(url, data=post_data, headers=headers)

        # Check the response
        if response.status_code == 200:
            print('Posted successfully')
        else:
            print('Post failed')
            print(response.json())

        return HttpResponse(access_token)

