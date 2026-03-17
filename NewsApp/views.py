import datetime

import pandas as pd
from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.http import FileResponse, HttpResponse
from django.contrib import messages
import os
import random
from gtts import gTTS
# from django.contrib.auth.models import User
from django.urls import reverse
from django.conf import settings
import json

from matplotlib import pyplot as plt

from NewsApp import models, forms
from NewsApp.models import Post, Category, DeviceToken
from agriApp.models import Crops, Crop_apmc_rate
from namma_app.models import CustomUser
from django.utils import timezone

df = pd.read_excel('static/villages.xlsx')
# Create your views here.


def registration(request):
    return render(request,'namma_app/user_registration.html')
def context_data():
    context = {
        'site_name': 'Nammaportal',
        'page' : 'home',
        'page_title' : 'News Portal',
        'categories' : models.Category.objects.filter(status = 1).all(),
    }
    return context

# Create your views here.
def home(request):
    context = context_data()
    posts = models.Post.objects.filter(status = 1).order_by('-date_created').all()
    context['page'] = 'home'
    context['page_title'] = 'Home'
    context['latest_top'] = posts[:2]
    context['latest_bottom'] = posts[2:12]
    print(posts)
    return render(request, 'home.html', context)


from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def home_api(request):

    posts = Post.objects.filter(status=1).order_by('-date_created')
    print(posts)

    latest_top = posts[:2]
    latest_bottom = posts[2:12]

    top_posts = []
    bottom_posts = []

    for i in latest_top:
        print(i.id, i.title, i.banner_path.url)
        top_posts.append({
            "id": i.id,
            "title": i.title,
            "image": i.banner_path.url if i.banner_path else None,
            "date_created": i.date_created
        })

    for i in latest_bottom:
        bottom_posts.append({
            "id": i.id,
            "title": i.title,
            "image": i.banner_path.url if i.banner_path else None,
            "date_created": i.date_created
        })

    data = {
        "page": "home",
        "page_title": "Home",
        "latest_top": top_posts,
        "latest_bottom": bottom_posts
    }

    return Response(data)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def view_post_api(request, pk):
    print("id:",pk)

    try:
        post = models.Post.objects.get(id=pk)
        print(post)
    except models.Post.DoesNotExist:
        return Response({"error": "Post not found"}, status=404)

    # increase view count
    post.views_count += 1
    post.save()

    # post details
    post_data = {
        "id": post.id,
        "title": post.title,
        "content": post.content,
        "image": post.banner_path.url if post.banner_path else None,
        "views_count": post.views_count,
        "date_created": post.date_created,
        "author": post.user.first_name
    }
    print(post_data)
    # latest posts
    latest_posts = models.Post.objects.exclude(id=pk).filter(status=1).order_by('-date_created')[:10]
    print(latest_posts)
    latest_data = []

    for i in latest_posts:
        latest_data.append({
            "id": i.id,
            "title": i.title,
            "image": i.banner_path.url if i.banner_path else None,
            "date_created": i.date_created
        })

    # comments
    comments = models.Comment.objects.filter(post=post)

    comment_data = []

    for c in comments:
        comment_data.append({
            "id": c.id,
            "user": c.user.first_name,
            "comment": c.comment,
            "date_created": c.date_created
        })

    data = {
        "page": "post",
        "page_title": post.title,
        "post": post_data,
        "latest": latest_data,
        "comments": comment_data
    }

    return Response(data)

@api_view(['POST'])
def save_fcm_token(request):

    user = request.user
    token = request.data.get("token")

    if not token:
        return Response({"error": "Token required"}, status=400)

    DeviceToken.objects.update_or_create(
        user=user,
        token=token
    )
    print("Token is created")
    return Response({
        "status": True,
        "message": "Welcome.."
    })


import firebase_admin.messaging
import firebase_admin.messaging
from .models import DeviceToken

def send_push_notification(title, body, image_url=None):
    tokens = list(DeviceToken.objects.values_list('token', flat=True))

    if not tokens:
        return

    notification = firebase_admin.messaging.Notification(
        title=title,
        body=body,
        image=image_url  # 👈 image URL here
    )

    message = firebase_admin.messaging.MulticastMessage(
        notification=notification,
        tokens=tokens,
    )

    response = firebase_admin.messaging.send_multicast(message)
    print("Success:", response.success_count)


#login
def login_user(request):
    logout(request)
    resp = {"status":'failed','msg':''}
    username = ''
    password = ''
    if request.POST:
        username = request.POST['username']
        password = request.POST['password']
        user = CustomUser.objects.filter(mobile_number=username).first()

        if not user:
            print("User not Registered please register here..")

            resp['msg'] = "User not registered please register"

            return HttpResponse(json.dumps(resp), content_type='application/json')

            # return redirect(redirect_url)

        print("mobile number registered")
        user = authenticate(mobile_number=username, password=password)
        if user is not None:
                if user.is_active:
                    login(request, user)
                    resp['status']='success'
                else:
                    resp['msg'] = "Incorrect password"
        else:
                resp['msg'] = "Incorrect password"

        return HttpResponse(json.dumps(resp),content_type='application/json')



#Logout
def logoutuser(request):
    logout(request)
    return redirect('/')


@login_required
def update_profile(request):
    context = context_data()
    context['page_title'] = 'Update Profile'
    user = CustomUser.objects.get(id = request.user.id)
    if not request.method == 'POST':
        form = forms.UpdateProfile(instance=user)
        context['form'] = form
        print(form)
    else:
        form = forms.UpdateProfile(request.POST, instance=user)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile has been updated")
            return redirect("profile-page")
        else:
            context['form'] = form
            
    return render(request, 'update_profile.html',context)


@login_required
def update_password(request):
    context = context_data()
    context['page_title'] = "Update Password"
    if request.method == 'POST':
        form = forms.UpdatePasswords(user = request.user, data= request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,"Your Account Password has been updated successfully")
            update_session_auth_hash(request, form.user)
            return redirect("profile-page")
        else:
            context['form'] = form
    else:
        form = forms.UpdatePasswords(request.POST)
        context['form'] = form
    return render(request,'update_password.html',context)

@login_required
def profile(request):
    context = context_data()
    context['page'] = 'profile'
    context['page_title'] = "Profile"
    return render(request,'profile.html', context)

@login_required
def manage_post(request, pk = None):
    context = context_data()
    if not pk is None:
        context['page']='edit_post'
        context['page_title']='Edit Post'
        context['post']=models.Post.objects.get(id=pk)
        for k,v in context.items():
            print(f"{k},':'{v}")
    else:
        context['page']='new_post'
        context['page_title']='New Post'
        context['post']={}

    return render(request, 'manage_post.html',context)

@login_required
def stall_post(request, pk = None):
    context = context_data()
    context = {
        'site_name': 'Nammaportal',
        'page': 'home',
        'page_title': 'Krushi Mela',
        'categories': models.Category.objects.filter(status=1,name='Krushi mela').all(),
    }
    print(context)
    for c in context['categories']:
        print(c.id,c.name)
    if not pk is None:
        context['page']='edit_post'
        context['page_title']='Edit Post'
        context['post']=models.Post.objects.get(id=pk)
        for k,v in context.items():
            print(f"{k},':'{v}")
    else:
        context['page']='new_stall'
        context['page_title']='New Stall'
        context['post']={}
        district=['Bagalkote', 'Ballari', 'Belagavi', 'Bengaluru Rural', 'Bengaluru Urban', 'Bidar', 'Chamarajanagara', 'Chikkaballapura', 'Chikkamagaluru', 'Chitradurga', 'Dakshina Kannada', 'Davangere', 'Dharwad', 'Gadag', 'Hassan', 'Haveri', 'Kalaburagi', 'Kodagu', 'Kolar', 'Koppal', 'Mandya', 'Mysuru', 'Raichur', 'Ramanagara', 'Shivamogga',
           'Tumakuru', 'Udupi', 'Uttara Kannada', 'Vijayanagar', 'Vijayapura', 'Yadgir']
        context['d']=district

    return render(request, 'stall_registration.html',context)


@login_required
def save_post(request):
    resp={'status':'failed', 'msg':'','id':None}
    if request.method == 'POST':
        if request.POST['id'] == '':
            form = forms.savePost(request.POST, request.FILES)
        else:
            post = models.Post.objects.get(id=request.POST['id'])
            form = forms.savePost(request.POST, request.FILES, instance= post)
    
        if form.is_valid():
            form.save()
            if request.POST['id'] == '':
                postID = models.Post.objects.all().last().id
            else:
                postID = request.POST['id']
            resp['id'] = postID
            resp['status'] = 'success'
            messages.success(request, "Post has been saved successfully.")
            send_push_notification(
            title="New Post",
            body=post.title,
            image_url=post.banner_path.url if post.banner_path else None
        )
        else:
            for field in form:
                for error in field.errors:
                    if not resp['msg'] == '':
                        resp['msg'] += str('<br />')
                    resp['msg'] += str(f"[{field.label}] {error}")

    else:
        resp['msg'] = "Request has no data sent."
    return HttpResponse(json.dumps(resp), content_type="application/json")


def fetch_apmc_rates(url):
    """ Function implemented to webscraping a market rates from weblink"""
    import requests
    from bs4 import BeautifulSoup
    import pandas as pd

    # URL to scrape
    # url = "https://krama.karnataka.gov.in/MainPage/DailyMrktPriceRep2?Rep=Com&CommCode=2&VarCode=1&Date=19/01/2025&CommName=Paddy%20/%20%E0%B2%AD%E0%B2%A4%E0%B3%8D%E0%B2%A4&VarName=Paddy%20/%20%E0%B2%AD%E0%B2%A4%E0%B3%8D%E0%B2%A4-1"

    # Send a GET request to the URL
    print("request sending")
    response = requests.get(url)
    response.raise_for_status()  # Check for request errors
    print(response.status_code)

    # Parse the HTML content
    soup = BeautifulSoup(response.content, 'html.parser')

    # Find the table in the HTML
    table = soup.find('table')
    print(table)
    from translate import Translator
    translator = Translator(to_lang="kn")  # Translate to kannada

    if table:
        df = pd.read_html(str(table))[0]
        df_table = df.iloc[:, [2, 4, 5, 6]]
        new_df = pd.DataFrame(columns=df_table.columns)
        markets = df.iloc[:, 0].tolist()
        t_mar =[]
        v_list =[]
        for w in markets:
            t = translator.translate(w)
            t_mar.append(t)
        variety = df.iloc[:,2].tolist()
        for v in variety:
            v = translator.translate(v)
            v_list.append(v)
        mini = df.iloc[:, 4].tolist()
        mini[0] = translator.translate(mini[0])
        maxi = df.iloc[:, 5].tolist()
        maxi[0] = translator.translate(maxi[0])
        average = df.iloc[:, 6].tolist()
        average[0] = translator.translate(average[0])
        df_table = pd.DataFrame({
            'Market': t_mar,
            'Variety': v_list,
            'Min': mini,
            'max': maxi,
            'avg': average
        })
        rate_text=''
        print(df_table)
        for _, row in df_table.iloc[1:].iterrows():
            rate_text += f'<b>{row["Market"]}</b> ಮಾರುಕಟ್ಟೆಯಲ್ಲಿ {row["Variety"]} ವೆರೈಟಿ {row["avg"]} ರುಪಾಯಿ ಯಿಂದ {row["max"]} ರುಪಾಯಿ ವರೆಗೆ ಮಾರಾಟವಾಗಿದೆ. '+" "
        html_table = df_table.to_html(index=False, header=False)
    else:
        print("table not found")
    html_table += f"<br>{rate_text}"
    return html_table


def post_apmc_rates(request):
    print("post market prices")
    if request.method == "POST":
        title = request.POST.get('title')
        crop = request.POST.get('crop')
        url = request.POST.get('url')
        crp = Crops.objects.get(name=crop)
        table = fetch_apmc_rates(url)
        pname = Post.objects.get(title=title)
        if pname:
            Post.objects.filter(title=title).update(date_created=timezone.now(), content=table)
            print("updated time:",timezone.now())
            return HttpResponse("updated")

        Post.objects.create(
            user=request.user,
            category=Category.objects.get(name='APMC market'),
            title=title,
            short_description=f"Apmc market price of {crop}.",
            content=table,
            banner_path=crp.image_path,  # Ensure the file exists in the media directory
            status="1",  # Published
            meta_keywords="#Apmc market, #price, #crops, #farmer",
            date_created=timezone.now()
        )
        return HttpResponse("success")
    else:
        query = Crop_apmc_rate.objects.all()
        print(query)
        context = {
            "data": query
        }
        return render(request, 'post_apmc_rates.html', context)

def view_post(request, pk=None):
    context = context_data()
    post = models.Post.objects.get(id = pk)
    if post:
        post.views_count +=1
        post.save()
    print("content",post.content)
    context['page'] = 'post'
    context['page_title'] = post.title
    context['post'] = post
    context['latest'] = models.Post.objects.exclude(id=pk).filter(status = 1).order_by('-date_created').all()[:10]
    context['comments'] = models.Comment.objects.filter(post=post).all()
    context['actions'] = False
    if request.user.is_superuser or request.user.id == post.user.id:
        context['actions'] = True
    return render(request, 'single_post.html', context)

def save_comment(request):
    resp={'status':'failed', 'msg':'','id':None}
    if request.method == 'POST':
        if request.POST['id'] == '':
            form = forms.saveComment(request.POST)
        else:
            comment = models.Comment.objects.get(id=request.POST['id'])
            form = forms.saveComment(request.POST, instance= comment)
    
        if form.is_valid():
            form.save()
            if request.POST['id'] == '':
                commentID = models.Post.objects.all().last().id
            else:
                commentID = request.POST['id']
            resp['id'] = commentID
            resp['status'] = 'success'
            messages.success(request, "Comment has been saved successfully.")
        else:
            for field in form:
                for error in field.errors:
                    if not resp['msg'] == '':
                        resp['msg'] += str('<br />')
                    resp['msg'] += str(f"[{field.label}] {error}")

    else:
        resp['msg'] = "Request has no data sent."
    return HttpResponse(json.dumps(resp), content_type="application/json")

@login_required
def list_posts(request):
    context = context_data()
    context['page'] = 'all_post'
    context['page_title'] = 'All Posts'
    if request.user.is_superuser:
        context['posts'] = models.Post.objects.order_by('-date_created').all()
    else:
        context['posts'] = models.Post.objects.filter(user=request.user).all()

    context['latest'] = models.Post.objects.filter(status = 1).order_by('-date_created').all()[:10]
    
    return render(request, 'posts.html', context)


def category_posts(request,pk=None):
    context = context_data()
    if pk is None:
        messages.error(request,"File not Found")
        return redirect('home-page')
    try:
        category = models.Category.objects.get(id=pk)
    except:
        messages.error(request,"File not Found")
        return redirect('home-page')

    context['category'] = category
    context['page'] = 'category_post'
    context['page_title'] = f'{category.name} Posts'
    context['posts'] = models.Post.objects.filter(status = 1, category = category).all()
        
    context['latest'] = models.Post.objects.filter(status = 1).order_by('-date_created').all()[:10]
    
    return render(request, 'category.html', context)


def krushimela(request):
    context = {
        'site_name': 'Nammaportal',
        'page': 'home',
        'page_title': 'Krushimela',

    }

    category = Category.objects.filter(status=1,name='Krushi mela')
    print(category)
    for c in category:
        cat = c
    context['category']='Krushimela'
    context['stall']='stall'
    context['posts'] = models.Post.objects.filter(status=1, category=cat).all()
    print("contex:",context)
    context['latest'] = models.Post.objects.filter(status=1,category=cat).order_by('-date_created').all()[:5]

    return render(request, 'category.html', context)

@login_required
def delete_post(request, pk = None):
    resp = {'status':'failed', 'msg':''}
    if pk is None:
        resp['msg'] = 'Post ID is Invalid'
        return HttpResponse(json.dumps(resp), content_type="application/json")
    try:
        post = models.Post.objects.get(id=pk)
        post.delete()
        messages.success(request, "Post has been deleted successfully.")
        resp['status'] = 'success'
    except:
        resp['msg'] = 'Post ID is Invalid'
    
    return HttpResponse(json.dumps(resp), content_type="application/json")


@login_required
def delete_comment(request, pk = None):
    resp = {'status':'failed', 'msg':''}
    if pk is None:
        resp['msg'] = 'Comment ID is Invalid'
        return HttpResponse(json.dumps(resp), content_type="application/json")
    try:
        comment = models.Comment.objects.get(id=pk)
        comment.delete()
        messages.success(request, "Comment has been deleted successfully.")
        resp['status'] = 'success'
    except:
        resp['msg'] = 'Comment ID is Invalid'
    
    return HttpResponse(json.dumps(resp), content_type="application/json")


def post_to_facebook_group(group_id, message, access_token):
    """
    Post a message to a Facebook group using the Graph API.

    :param group_id: The ID of the Facebook group
    :param message: The message to post
    :param access_token: Your Facebook Graph API access token
    :return: The response from the API
    """
    url = f"https://graph.facebook.com/v21.0/{group_id}/feed/"
    payload = {
        'message': message,
        'access_token': access_token
    }
    import requests
    response = requests.post(url, data=payload)

    if response.status_code == 200:
        print("Post published successfully.")
    else:
        print(f"Failed to publish post: {response.status_code}")
        print(response.json())

    return response.json()


# Example Usage

def auto_fb_post(request):
    print(request.user)
    group_id = "176677531098436"
    access_token = "EAAJpge1ez2oBO71d58hagv7Smzqoi4oCXvodGELYlbUErQq4am3Inf4NvZABidKQb8Li8ZBL1Aria74oDCEZBE3QPG5ApNc33byDOHlRqDyF8IxWWDqyWsfiTZB7Pk3Syu8hfVuZAmsSsqg8Bnefm4HsnMNCsEjkZCAUAGJTNW1lt2meZCRAFjhEY8TZBNkHZBfEIiCWnoYVBrDyl9TMZCddYOj4CWTiXNcTyFIbxeAXKAQNXtfKXZB15grRKXErM1pbAkCA0WLUAZDZD"
    # access_token = "EAAJpge1ez2oBO46y3GHAnWnCSu90xn4Rl1z4hQKTo31h7JC8ZC7S6S7D4BOfFG2PeavCRr1Yy1H8wkLWIrSXJJkj7Tqea9ubqzqfwcn0JLLqHYEJXsUzUkLVG2t1J6crvuZBkt31ZBNAFigZBltxJ5STSwtjyVNeEQnGoosnDlWK8IkRkMSDy1ZCguP6ruOVZBimf65ZA4k74znvZBo0BDcC6vNj3ZByjeVUXlI5vkiiu6cv2ZAuJaUNtZC6qxOzgACsOYt5ESS4gZDZD"  # Generate this from Facebook Graph API
    message = "Hello, this is post from Anjaneya!"
    post_to_facebook_group(group_id, message, access_token)
    return HttpResponse("success")



import matplotlib.animation as animation

def create_text_video_with_matplotlib(text_list, output_file='output_video34.mp4', fps=24):
    fig, ax = plt.subplots(figsize=(12.8, 7.2))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')

    text_obj = ax.text(0.5, 0.5, '', fontsize=30, ha='center', va='center', color='white')

    def update(frame):
        text_obj.set_text(text_list[frame % len(text_list)])
        return text_obj,

    ani = animation.FuncAnimation(fig, update, frames=len(text_list), interval=2000)
    ani.save(output_file, fps=fps, writer='ffmpeg', extra_args=['-vcodec', 'libx264'])

    print(f"Video created: {output_file}")

# Example usage
text_slides = [
    "Welcome to our Video!",
    "This is created from text.",
    "Thanks for watching!"
]


def video(request):
    # Create video
    print(request)
    create_text_video_with_matplotlib(text_slides)
    return HttpResponse("success")

AUDIO_DIR = settings.MEDIA_ROOT

# Ensure media directory exists
if not os.path.exists(AUDIO_DIR):
    os.makedirs(AUDIO_DIR)
def text_to_speech(request):
    """Render text input page and generate TTS audio."""
    if request.method == "POST":
        text = request.POST.get('text', '').strip()
        if text:
            filename = f"audio_{random.randint(1, 10000)}.mp3"
            filepath = os.path.join(AUDIO_DIR, filename)

            # Convert text to speech and save
            tts = gTTS(text, lang='kn', slow=False)
            tts.save(filepath)

            return redirect('list_audio')  # Redirect to audio list page

    return render(request, 'text_audio.html')

def list_audio(request):
    """List all generated audio files."""
    audio_files = [f for f in os.listdir(AUDIO_DIR) if f.endswith(".mp3")]
    return render(request, 'audio_list.html', {'audio_files': audio_files})

def download_audio(request, filename):
    """Allow users to download audio files."""
    filepath = os.path.join(AUDIO_DIR, filename)
    if os.path.exists(filepath):
        return FileResponse(open(filepath, 'rb'), as_attachment=True)
    return HttpResponse("File not found.", status=404)

def delete_audio(request, filename):
    """Delete an audio file."""
    filepath = os.path.join(AUDIO_DIR, filename)
    if os.path.exists(filepath):
        os.remove(filepath)
    return redirect('list_audio')

def contact(request):
    return render(request, 'contact.html')

def privacy(request):
    return render(request, 'privacy.html')

def about(request):
    return render(request, 'about_us.html')



