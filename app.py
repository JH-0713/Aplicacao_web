from flask import Flask, flash
from flask import render_template, redirect, request, url_for
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from sqlalchemy import select
from sqlalchemy.util import methods_equivalent

from API_routes import route

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret!'

@app.route('/')
def index():
    return redirect(url_for('get_tables'))


@app.route('/listar_tabelas')
def get_tables():
    lista_1 = route.listar_lista_1()
    lista_a = route.listar_lista_a()
    print('lista_1',lista_1)
    print('-' * 150)
    print('lista_a',lista_a)
    print('-' * 150)
    lista_1a = route.listar_lista_1a()
    print('lista_1a',lista_1a)
    return render_template('pagina1.html',lista_1=lista_1,lista_a=lista_a,lista_1a=lista_1a)

@app.route('/cadastrar_l1', methods=['POST'])
def post_tabela_l1():
    if request.method == 'POST':
        text1 = request.form['form_texto']
        num1 = request.form['form_num']
        esco1 = request.form['form_esc']
        if not text1 or not num1 or not esco1:
            print('ERROR')
            return redirect(url_for('get_tables'))
        try:
            route.postar_lista_1(text1,num1,esco1)
            return redirect(url_for('get_tables'))
        except Exception as e:
            print(f'Error: {e}')
            return redirect(url_for('get_tables'))

@app.route('/cadastrar_la', methods=['POST'])
def post_tabela_la():
    if request.method == 'POST':
        text1 = request.form['form_texto1']
        num1 = request.form['form_num1']
        if not text1 or not num1:
            print('ERROR')
            return redirect(url_for('get_tables'))
        try:
            route.postar_lista_a(text1,num1)
            return redirect(url_for('get_tables'))
        except Exception as e:
            print(f'Error: {e}')
            return redirect(url_for('get_tables'))

@app.route('/cadastrar_l1a', methods=['POST'])
def post_tabela_l1a():
    if request.method == 'POST':
        lista_id_1 = request.form['form-id-1']
        lista_id_a = request.form['form-id-a']
        if not lista_id_1 or not lista_id_a:
            print('ERROR')
            return redirect(url_for('get_tables'))
        try:
            route.postar_lista_1a(lista_id_1,lista_id_a)
            return redirect(url_for('get_tables'))
        except Exception as e:
            print(f'Error: {e}')
            return redirect(url_for('get_tables'))

if __name__ == "__main__":
    app.run(debug=True,host='0.0.0.0',port=5005)
