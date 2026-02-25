import requests
from datetime import datetime


# TWILLIO

def send_message(to, body):
    data = {'To': to,'MessagingServiceSid': ssid,'Body': body}
    res = requests.post(url, data=data, auth=(accID, token))
    print(res.status_code)
    return res.content.decode()

# send_message('(647) 205-9161', 'Hey, check this out    https://form.jotform.com/260528236832054')
send_message('(647) 205-9161', 'Hello, check this out    https://tinyurl.com/rccgstrongtower')


# JOTFORM 100 submissions/month

def get_submissions():
    mem_list = []
    res = requests.get(url)
    
    for i in list(res.json()['content']):
        data = i['answers']
        
        try:
            phone = data['5']['answer']['full']
        except:
            phone = data['5']['answer']
        name = ' '.join(list(data['4']['answer'].values()))
        email = data['6']['answer']
        birthday = data['8']['prettyFormat'].replace(' ','-')
        created_at = i['created_at'].split(' ')[0]
        mem_list.append((name,birthday,phone,email,created_at))
    return mem_list


def get_celebrants():
    today = today = datetime.today().strftime('%d-%m');print(today)
    celebrants = [i for i in get_submissions() if i[1]==today]
    return celebrants


def get_first_timers():
    mem = get_submissions()
    today = datetime.today().strftime('%Y-%m-%d')
    first_timers = [i for i in mem if i[-1]==today]
    return first_timers


def send_submission(fn,ln,phone,email,b_day,b_month):
    headers = {'Content-Type': 'application/x-www-form-urlencoded'}
    data = f'submission[4_first]={fn}&submission[4_last]={ln}&submission[5]={phone}&\
             submission[6]={email}&submission[8_first]={b_day}&submission[8_last]={b_month}'
    res = requests.post(url,headers=headers, data=data)
    return res.json()

# test submissions
# send_submission('tar','tar','2222222222','test3@example.com','24','02')
print(get_submissions())
print(get_first_timers())
print(get_celebrants())
