# TWILLIO
import requests


def send_message(to, body):
    ssid = 'MG386688430eab0460abd286497f220155'

    data = {'To': to,'MessagingServiceSid': ssid,'Body': body}
    res = requests.post(url, data=data, auth=(accID, token))
    print(res.status_code)
    return res.content.decode()

# send_message('+16476066185', 'Babe, check this out    https://form.jotform.com/260528236832054')


# JOTFORM
apiKey = '84a84494094f92131474196c582d567a'
formID = '260528236832054'

def get_answers():
    mem_list = []
    res = requests.get(f'https://api.jotform.com/form/{formID}/submissions?apiKey={apiKey}')
    for i in list(res.json()['content']):
        data = list(i['answers'].values()
        name = ' '.join(list(data[3]['answer'].values()))
        phone = data[4]['answer']['full']
        email = data[5]['answer']
        birthday = data[6]['prettyFormat']
        mem_list.append((name,birthday,phone,email))
    return mem_list

# get_answers()
