import urllib.request, json
try:
    signup_data = '{"email": "tester999@example.com", "password": "Password123!", "name": "Tester"}'
    req = urllib.request.Request('http://127.0.0.1:8000/api/v1/auth/signup', data=signup_data.encode('utf-8'), headers={'Content-Type': 'application/json'})
    res = urllib.request.urlopen(req)
    print("Signup:", res.read().decode())
except Exception as e:
    print("Signup err:", e)

try:
    login_req = urllib.request.Request('http://127.0.0.1:8000/api/v1/auth/login', data='username=tester999%40example.com&password=Password123!'.encode('utf-8'), headers={'Content-Type': 'application/x-www-form-urlencoded'})
    login_res = urllib.request.urlopen(login_req)
    token = json.loads(login_res.read().decode())['access_token']

    chat_req = urllib.request.Request('http://127.0.0.1:8000/api/v1/sidekick/chat', data=json.dumps({'messages': [{'role':'user', 'content':'Create a machine learning roadmap'}]}).encode('utf-8'), headers={'Content-Type': 'application/json', 'Authorization': 'Bearer ' + token})
    chat_res = urllib.request.urlopen(chat_req)
    print("Chat response:", chat_res.read().decode())
except Exception as e:
    print("Chat err:", e)
