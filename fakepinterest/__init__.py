import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_bcrypt import Bcrypt

app = Flask(__name__)

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
INSTANCE_DIR = os.path.join(os.path.dirname(BASE_DIR), 'instance')

app.config['SECRET_KEY'] = 'a0234ef84c1bd86192d7e85da86b8d23'
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
# app.config['SQLALCHEMY_DATABASE_URI'] = (
#     'sqlite:///' + os.path.join(INSTANCE_DIR, 'comunidade.db')
# )
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
# Configuramos o local de salvamento da foto de um usuário
app.config['UPLOAD_FOLDER'] = 'static/fotos_posts'

database = SQLAlchemy(app)
bcrypt = Bcrypt(app)

login_manager = LoginManager(app)
login_manager.login_view = 'homepage'

from fakepinterest import models, routes




# from flask import Flask
# from flask_sqlalchemy import SQLAlchemy
# from flask_login import LoginManager
# from flask_bcrypt import Bcrypt
# import os

# # Criamos o app
# app = Flask(__name__)


# basedir = os.path.abspath(os.path.dirname(__file__))

# app.config['SQLALCHEMY_DATABASE_URI'] = (
#     'sqlite:///' + os.path.join(basedir, 'comunidade.db')
# )

# # Configuramos a localização do nosso banco de dados

# # Criamos a chave de segurança
# app.config['SECRET_KEY'] = 'a0234ef84c1bd86192d7e85da86b8d23'

# # Criamos o nosso bcrypt
# bcrypt = Bcrypt(app)
# # Criamos o login Manager
# login_manager = LoginManager(app)
# login_manager.login_view = 'homepage'

# database = SQLAlchemy(app)
# # print("INSTANCE PATH:", app.instance_path)
# # print("DB FINAL:", os.path.join(app.instance_path, "comunidade.db"))

# print("APP OBJ:", id(app))
# print("DB OBJ:", id(database))

# # importamos o nosso routes
# from fakepinterest import models
# from fakepinterest import routes