from typing import TextIO

import requests

base_url = 'http://192.168.0.8:5004'

def listar_lista_1():
    url = f'{base_url}/get_lista_1'

    result = requests.get(url)
    return result.json()

def listar_lista_a():
    url = f'{base_url}/get_lista_a'

    result = requests.get(url)
    return result.json()

def listar_lista_1a():
    url = f'{base_url}/get_lista_1a'

    result = requests.get(url)
    return result.json()

def postar_lista_1(texto,numero,escolha):
    url = f'{base_url}/post_lista_1'

    formul = {
        "form-text":texto,
        "form-num":numero,
        "form-esc":escolha
    }
    try:
        result = requests.post(url,json=formul)
        return result.json()
    except Exception as e:
        print(f'Error {e}')
        return {"msg": f'{e}',"status":"ERROR"}

def postar_lista_a(texto1,numero1):
    url = f'{base_url}/post_lista_a'

    formul = {
        "form-text1":texto1,
        "form-num1":numero1,
    }
    try:
        result = requests.post(url,json=formul)
        return result.json()
    except Exception as e:
        print(f'Error {e}')
        return {"msg": f'{e}',"status":"ERROR"}

def postar_lista_1a(id1,ida):
    url = f'{base_url}/post_lista_1a'

    formul = {
        "form-id-1":id1,
        "form-id-a":ida,
    }
    try:
        result = requests.post(url,json=formul)
        return result.json()
    except Exception as e:
        print(f'Error {e}')
        return {"msg": f'{e}',"status":"ERROR"}
