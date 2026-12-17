from PyQt5.uic import *
from PyQt5.QtWidgets import *
from numpy import *
from pickle  import *
e={}
def clear():
    w.a1.clear()
    w.a2.clear()
    w.a3.clear()
    w.lw.clear()
    w.tw.clear()
    w.a1.setfocus()
def cree():
    f=open("eleve.dat","wb")
    f.close()
def ajouter():
    ide=w.a1.text()
    np=w.a2.text()
    my=w.a3.text()
    if ide=="" or np=="" or my=="" :
        QMessageBox.critical(w,"erreur","il faut entrer les donner")
    elif not len(ide)==4 or not ide.isdecimal():
        QMessageBox.critical(w,"erreur","identifiant non valide")
    elif not alpha(np):
        QMessageBox.critical(w,"erreur","votre nom et prenom non correct")
    elif not 0<=float(my)<=20:
        QMessage.Box.critical(w,"erreur","votre moyenne n'est pas correct")
    elif  w.cb.currentText=="choisir une ville":
        QMessageBox.critical(w,"erreur","il faut choisir une ville")
    elif not w.r1.isChecked() and not w.r2.isChecked():
        QMessageBox.critical(w,"erreur","il faut choisir votre genre")
    else:
        e["id"]=ide
        e["nomp"]=np
        e["moy"]=my
        if w.r1.isChecked():
            e["genre"]="masculin"
        else:
            e["genre"]="feminin"
        e["ville"]=w.cb.currentText()
        f=open("eleve.dat","ab")
        dump(e,f)
        f.close()
        QMessageBox.information(w,"ajouter","personne ajouter")
def alpha(np):
    i=0
    b=True
    while(i<len(np) and b):
        if "A"<=np[i].upper()<="Z":
            i=i+1
        else:
            b=False
        return b
def affiche ():
    w.tw.setRowCount(0)
    f=open("eleve.dat","rb")
    i=0
    fin=False
    while fin==False:
        try:
            e=load(f)
            w.tw.insertRow(i)
            w.tw.setItem(i,0,QTableWidgetItem(e["id"]))
            w.tw.setItem(i,1,QTableWidgetItem(e["nomp"]))
            w.tw.setItem(i,2,QTableWidgetItem(e["moy"]))
            w.tw.setItem(i,3,QTableWidgetItem(e["genre"]))
            w.tw.setItem(i,4,QTableWidgetItem(e["ville"]))
            i=i+1
        except:
            fin=True
    f.close()
def admis():
    w.lw.clear()
    f=open("eleve.dat","rb")    
    fin=False
    while fin==False:
        try:
            e=load(f)
            if float(e["moy"])>=10:
                w.lw.addItem(e["id"]+"***"+e["nomp"]+"***"+str(e["moy"]))
        except:
            fin=True
    f.close()
def classement():
    n=taille()
    t=array([{}]*n)
    f=open("eleve.dat","rb")
    for i in range (n):
        t[i]=load(f)
    b=False
    while b==False:    
        b=True
        for i in range (n-1):
            if t[i]["my"]<t[i+1]["my"]:
                t[i],t[i+1]=t[i+1],t[i]
                b=False
    f.close()
    w.tw.setRowCount(0)
    for i in range (n):
        w.tw.insertRow(i)
        w.tw.setItem(i,0,QTableWidgetItem(e["id"]))
        w.tw.setItem(i,1,QTableWidgetItem(e["nomp"]))
        w.tw.setItem(i,2,QTableWidgetItem(e["moy"]))
        w.tw.setItem(i,3,QTableWidgetItem(e["genre"]))
        w.tw.setItem(i,4,QTableWidgetItem(e["ville"]))
def taille():
    f=open("eleve.dat","rb")
    n=0
    fin=False
    while fin==False:
        try:
            e=load(f)
            n=n+1
        except:
            f=True
    f.close()
    return(n)
def statistiques():
    n=taille()
    w.lw.clear()
    f=open("eleve.dat","rb")
    e=load(f)
    nb=0
    m=0
    maxm=e["moy"]
    maxnomp=e["nomp"]
    maxid=e["id"]
    for i in range(n):
        e=load(f)
        m=m+e["moy"]
        if maxm < e["moy"] :
            maxm=e["moy"]
            maxnomp=e["nomp"]
            maxid=e["id"]
        elif maxm < e["moy"] :
            maxm= maxm+e["moy"]
            maxnomp=maxnomp+e["nomp"]
            maxid=maxid+e["id"]
        if e["moy"]>=10:
            nb=nb+1
        
    w.lw.addItem("*********************  Statistiques   **********************"+"\n")
    w.lw.addItem("Meilleure moyenne......: "+str(maxm))
    w.lw.addItem("Nom(s) prénom(s) et id : "+maxnomp + " #### " +maxid+"\n")
    w.lw.addItem("Moyenne de la classe....: "+str(m/n))
    w.lw.addItem("Pourcentage des admis.: "+str(nb/n*100)+"%")
    f.close()        
        



#P.P
app = QApplication([])
w=loadUi("interface.ui")
w.show()

w.b1.clicked.connect(ajouter)
w.b2.clicked.connect(clear)
w.b3.clicked.connect(affiche)
w.b4.clicked.connect(admis)
w.b5.clicked.connect(cree)
w.b6.clicked.connect(classement)
w.b7.clicked.connect(statistiques)