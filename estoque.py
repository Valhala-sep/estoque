#Iportação de arquivos externos (pyqt5=janelas/ mysql = banco de dados sql)

import pyqt5 import uic, QtWidgets
import mysql.connector

numero_id = 0

#acesso ao banco de dados sql após database criado (user = user qual foi criado o banco/ passwd = senha do user / database = nome do database)

banco = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="1243",
    database="produto"
)  

#Defininco comandos da tela principal
def funcao_principal():
    linha1 = formulario.lineEdit.text()
    linha2 = formulario.lineEdit_2.text()
    linha3 = formulario.lineEdit_3.text()

    print("Codigo:",linha1)
    print("Descricao:",linha2)
    print("Preco",linha3)

    cursor = banco.cursor()
    comando_SQL = "INSERT INTO cadastrar_produto (nome,quantidade,preco) VALUES (%s,%s,%s)"
    dados = (str(linha1),str(linha2),str(linha3))
    cursor.execute(comando_SQL,dados)
    banco.commit()
    formulario.lineEdit.setText("")
    formulario.lineEdit_2.setText("")
    formulario.lineEdit_3.setText("")

#Chamando segunda tela e definindo as funções de cada componente   

def chama_segunda_tela():
   segunda_tela.show()

   cursor = banco.cursor()
   comando_SQL = "SELECT * FROM cadastrar_produto"
   cursor.execute(comando_SQL)
   dados_lidos = cursor.fetchall()
   print(dados_lidos[0][0])

   segunda_tela.tableWidget.setRowCount(len(dados_lidos))
   segunda_tela.tableWidget.setColumnCount(4)

   for i in range(0, len(dados_lidos)):
        for j in range(0, 4):
           segunda_tela.tableWidget.setItem(i,j,QtWidgets.QTableWidgetItem(str(dados_lidos[i][j]))) 

#Função de edição de dados, após
def editar_dados():
    global numero_id

    linha = segunda_tela.tableWidget.currentRow()
    
    cursor = banco.cursor()
    cursor.execute("SELECT id FROM cadastrar_produto")
    dados_lidos = cursor.fetchall()
    valor_id = dados_lidos[linha][0]
    cursor.execute("SELECT * FROM cadastrar_produto WHERE id="+ str(valor_id))
    produto = cursor.fetchall()
    tela_editar.show()

    
    tela_editar.lineEdit_2.setText(str(produto[0][1]))
    tela_editar.lineEdit_3.setText(str(produto[0][2]))
    tela_editar.lineEdit_4.setText(str(produto[0][3]))
    numero_id = valor_id

def salvar_valor_editado():
    global numero_id


    nome = tela_editar.lineEdit_2.text()
    quantidade = tela_editar.lineEdit_3.text()
    preco = tela_editar.lineEdit_4.text()
   
   #comando para salvar alterações feitas diretamente no banco de dados.
    cursor = banco.cursor()
    cursor.execute("UPDATE cadastrar_produto SET nome = '{}', quantidade = '{}', preco = '{}' WHERE id = {}".format(nome,quantidade,preco,numero_id))
    banco.commit()
   
    tela_editar.close()
    segunda_tela.close()
    chama_segunda_tela()

#autoexplicativo xD
def excluir_dados():

    linha = segunda_tela.tableWidget.currentRow()
    segunda_tela.tableWidget.removeRow(linha)

    cursor = banco.cursor()
    cursor.execute("SELECT id FROM cadastrar_produto")
    dados_lidos = cursor.fetchall()
    valor_id = dados_lidos[linha][0]
    #comando para deletar item diretamente do banco de dados
    cursor.execute("DELETE FROM cadastrar_produto WHERE id="+ str(valor_id))
    banco.commit()

#definição para chamar tela
app=QtWidgets.QApplication([])
#nome das telas feitas no pyqt5
formulario=uic.loadUi("formulario.ui")
segunda_tela=uic.loadUi("segunda_tela.ui")
tela_editar=uic.loadUi("editar.ui")
#definindo botões clicaveis e suas funções
formulario.pushButton.clicked.connect(funcao_principal)
formulario.pushButton_2.clicked.connect(chama_segunda_tela)
segunda_tela.pushButton_2.clicked.connect(excluir_dados)
segunda_tela.pushButton.clicked.connect(editar_dados)
tela_editar.pushButton.clicked.connect(salvar_valor_editado)

#comando para abrir o código em formato de janela
formulario.show()
app.exec()