import requests

page_id = '176677531098436'
url = "https://graph.facebook.com/"

url = ''.join([url, page_id, '/photos'])

# files = {'full_picture': open(filename, 'rb')}
access_token = 'EAAhZArhFrzo8BOxAMszZBPqnm0FMU9OB2nsRevcSqR6ni2dR86gv1FxcG2GOjp8R1VPiE3P954rMXxI7zaes2JoDAP3keYooViavivAWS5YEB0Q8S56BDZAoHoZCaUTk9qnT3HZBtYawZCZAswnKPwa5ChoEejayfAA3egy49IB2EnBJRWBluScvReyNJStuenKyRs78Y0OZCiLXgYLR7oruUEZAn0TMvkIcPvcpeEpq16yefrcogZCyiY1u6992LRrQZDZD'
payload = {
    'message': 'Hi Hi',
    'access_token': access_token
}
# <----Using facebook API we are posting your message to the page.
print("payload", payload)
r = requests.post(url, data=payload)
print(r.status_code)