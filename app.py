from flask import Flask,render_template,request,redirect,url_for
import sqlite3
app= Flask(__name__)


def conection ():
   conn= sqlite3.connect('alunos.db')
   cursor =  conn.cursor()
   cursor.execute('CREATE TABLE IF NOT EXISTS aluno (nome TEXT, idade TEXT, telefone TEXT )')
   conn.commit()
   conn.close()

conection()

@app.route('/')
def index():
    conn= sqlite3.connect('alunos.db')
    cursor =  conn.cursor()

    cursor.execute('SELECT * from aluno')
    alunos=cursor.fetchall()
    conn.commit()
    conn.close()

    return render_template('index.html',resultado=alunos)

@app.route('/adicionar',methods=['POST'])
def adicionar():
    nome=request.form['nome']
    idade=request.form['idade']
    telefone=request.form['telefone']

    conn= sqlite3.connect('alunos.db')
    cursor =  conn.cursor()

    

    cursor.execute('INSERT INTO  aluno (nome , idade ,telefone)VALUES (?,?,?)',(nome,idade,telefone))

    conn.commit()
    conn.close()
    return redirect(url_for('index'))

app.run(debug=True)


