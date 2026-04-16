# Configurar as rotas do nosso site os links
from flask import render_template, url_for, redirect # Importamos o redirect
from fakepinterest import app, database, bcrypt # Importamos o banco e o bcrypt para criptografar a senha
# Importamos o login_user para logar o usuário
from flask_login import login_required, current_user, login_user, logout_user
from fakepinterest.forms import FormCriarConta, FormLogin, FormFoto
# Importamos a tabela de usuários no banco de dados
from fakepinterest.models import Usuario, Foto
# Importamos duas bibliotecas
import os
from werkzeug.utils import secure_filename


@app.route('/', methods=['GET', 'POST'])
def homepage():
  formLogin = FormLogin()

  #Validamos o formulário de login
  if formLogin.validate_on_submit():
    # Procuramos o usuário que está tentando logar
    usuario = Usuario.query.filter_by(email=formLogin.email.data).first()
    #validamos o usuario e a senha
    print(usuario)
    print(formLogin.email.data)
    if usuario and bcrypt.check_password_hash(usuario.senha.encode('utf-8'), formLogin.senha.data):
      # Logamos o usuário e redirecionamos para a página de perfil do usuário
      login_user(usuario, remember=True)
      print('Logou')
      return redirect(url_for('perfil', id_usuario=usuario.id))
    
  print('Não logou')
  return render_template('home.html', form=formLogin)


@app.route('/criarconta', methods=['GET', 'POST'])
def criarconta():
  formcriarconta = FormCriarConta()
  # Validamos o formulário de criação de conta
  if formcriarconta.validate_on_submit():
    # Se estiver válido criamos o uauário
    # Criptografamos a senha
    senha = bcrypt.generate_password_hash(formcriarconta.senha.data).decode('utf-8')
    usuario = Usuario(username=formcriarconta.username.data, email=formcriarconta.email.data, senha=senha)
    # Armazenamos o usuário criado no banco de dados
    database.session.add(usuario)
    database.session.commit()
    #Logamos o usuário e colocamos o sistema para lembrar que o usuário já está logado.
    login_user(usuario, remember=True)
    # Redirecionamos o usuário
    return redirect(url_for('perfil', id_usuario=usuario.id))
  return render_template('criarconta.html', form=formcriarconta)


@app.route('/perfil/<id_usuario>', methods=['GET', 'POST'])
@login_required
def perfil(id_usuario):
  
  if int(id_usuario) == int(current_user.id):
    # O usuario está vendo o perfil dele
    
    form_foto = FormFoto()
    if form_foto.validate_on_submit():
      # Carregamos a foto que o usuário carregou
      arquivo = form_foto.foto.data
      # convertemos o nome do arquivo em um nome mais seguro
      nome_seguro = secure_filename(arquivo.filename)
      # Salvar o arquivo na pasta foto_posts
      caminho = os.path.join(os.path.abspath(os.path.dirname(__file__)), app.config['UPLOAD_FOLDER'], nome_seguro)
      arquivo.save(caminho)
      # Registramos o nome dessa foto no banco
      foto = Foto(imagem=nome_seguro, id_usuario=current_user.id)
     
      database.session.add(foto)
      database.session.commit()
      # Redirecionamos para a pagina de perfil
      return redirect(url_for('perfil', id_usuario=current_user.id))
    
    return render_template('perfil.html', usuario=current_user, form=form_foto)
  else:
   
    usuario = Usuario.query.get(int(id_usuario))
    return render_template('perfil.html', usuario=usuario, form=None)
  


@app.route('/logout')
@login_required
def logout():
  logout_user()
  return redirect(url_for('homepage'))

@app.route('/feed')
@login_required
def feed():
  # Recebe a lista de fotos de forma ordenada descendente
  fotos = Foto.query.order_by(Foto.data_criacao.desc()).all()
  return render_template('feed.html', fotos=fotos)