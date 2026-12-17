from tkinter import *
from CA import *
import random

root = Tk()                # fenêtre mère
root.title('Automate cellulaire 1D')

text1 = Label(text='Configuration initiale')
text1.pack()
              
config = Entry(width=56)   # configuration initiale de 56 caractères '0' ou '1'
config.pack()

canvas=Canvas(width=450,height=450,bg='lightgrey')
canvas.pack()

text2 = Label(text='Règle')
text2.pack()

rule = Entry(width=3)      # numéro règle CA élémentaire
rule.pack()


### Exercice 4 ###

def generer_random():
    cfg_alea = ""
    for i in range(56):
        chiffre = random.randint(0, 1)
        cfg_alea +=  str(chiffre)

    regle_alea = random.randint(0, 255)

    config.delete(0, END)
    config.insert(0, cfg_alea)

    rule.delete(0, END)
    rule.insert(0, str(regle_alea))

boutonRandom = Button(root, text='Random', command=generer_random)
boutonRandom.pack()


def executer() :           # lit les entrées des 2 champs-texte
                           # instancie un objet CA et exécute 56 générations   
    def affiche(i) :       # affiche la i-eme génération
        
        def cercle(x,y,r,color) :    # centré en (x,y) de rayon r de couleur color
            canvas.create_oval(x-r,y-r,x+r,y+r,fill=color)
            
        for j in range(1,len(ca.config)-1):
            if ca.config[j] == 0:
                cercle(10+2*(j-1)*rayon,10+2*rayon*i,4,'green')
            elif ca.config[j] == 1:
                cercle(10+2*(j-1)*rayon,10+2*rayon*i,4,'red')
                
    rayon = 4                                # rayon des cellules par défaut 
    ca = CA(config.get(),int(rule.get()))    # on crée un objet CA(configuration,regle)
    canvas.delete(ALL)   
    for j in range(56):                      # affiche les 56 générations
        affiche(j)
        ca.next()
        

boutonRun = Button(root,text='Run',command=executer)
boutonRun.pack()

boutonQuit=Button(text='Quit',command=root.destroy)
boutonQuit.pack()

root.mainloop()

