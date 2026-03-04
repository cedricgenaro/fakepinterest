# Importamos as bibliotecas
from flask import Flask, render_template, url_for
from fakepinterest import app






# Executamos o app - O if é uma segurança que faz com que só execute o app se for o arquivo main
if __name__ == '__main__':
  app.run(debug=True)
