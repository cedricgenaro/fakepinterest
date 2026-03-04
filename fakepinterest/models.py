# Criar a estrutura do nosso banco de dados
from fakepinterest import database, login_manager
from datetime import datetime
from flask_login import UserMixin

# Criamos a função que irá dar o retorno do Usuário de login
@login_manager.user_loader
def load_usuario(id_usuario):
  return Usuario.query.get(int(id_usuario))

class Usuario(database.Model, UserMixin):
  id = database.Column(database.Integer, primary_key=True)
  username = database.Column(database.String, nullable=False)
  email = database.Column(database.String, nullable=False, unique=True)
  senha = database.Column(database.String, nullable=False)
  # Faz a relação entre a tabela usuário e foto
  fotos = database.relationship('Foto', backref='usuario', lazy=True) # lazy, otimiza a forma de consulta ao banco de dados


class Foto(database.Model):
  id = database.Column(database.Integer, primary_key=True)
  imagem = database.Column(database.String, default='default.png') 
  data_criacao = database.Column(database.DateTime, nullable=False, default=datetime.utcnow())
  # Abaixo temos a chave estrangeira - a indicação do nome da tabela é em letra minuscula
  id_usuario = database.Column(database.Integer, database.ForeignKey('usuario.id'), nullable=False)
