import pytest
import os 
import sys 


#### objetivo: testando uma única função, serialize 

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# sys faz ref. ao sistema. precisamos acessar outros módulos em algum momento, para fazer testes integrados por exemplo 

from models.user_model import serialize_user
#importanto a função que quero testar aqui 


def test_serialize_user_completo():

    user_case = {
        'email': 'test@ex.com',
        'name': 'samuel',
        'address': '123 rua',
        'role': 'admin',
    }

    r_esperado = {
        'email': 'test@ex.com',
        'name': 'samuel',
        'address': '123 rua',
        'role': 'admin',
    }

    r = serialize_user(user_case)

    assert r == r_esperado
    #verifica e faz um de/para, se o resultado é igual ao resultado esperado 





def test_serialize_user_incompleto():

    user_case = {
        'email': 'test@ex.com',
    }

    r_esperado = {
        'email': 'test@ex.com',
        'name': '',
        'address': '',
        'role': 'cliente',
    }

    r = serialize_user(user_case)

    assert r == r_esperado
    #verifica e faz um de/para, se o resultado é igual ao resultado esperado 
    



def test_serialize_user_incompleto():

    user_case = {

    }

    r_esperado = {
        'email': None,
        'name': '',
        'address': '',
        'role': 'cliente',
    }

    r = serialize_user(user_case)

    assert r == r_esperado
    #verifica e faz um de/para, se o resultado é igual ao resultado esperado 
    


def test_serialize_n_inteiro():

    with pytest.raises(AttributeError):
        serialize_user(123456)



    
def test_serialize_string():

    with pytest.raises(AttributeError):
        serialize_user('string')


    #asssert é substituito pelo with


#acima estamos falando que ao enviar string ou numeros inteiros deve me retornar um erro, porque não é esperado esse tipo de dado 



def test_serialize_user_inesperado():

    user_case = {
        'email': 1234,
        'name': ['nomedednide', '1dffvffvf'],
        'address': {'rua':'ola'},
        'role': True,


    }

    r_esperado = {
        'email': 1234,
        'name': ['nomedednide', '1dffvffvf'],
        'address': {'rua':'ola'},
        'role': True,
    }

    r = serialize_user(user_case)

    assert r == r_esperado
    #verifica e faz um de/para, se o resultado é igual ao resultado esperado 