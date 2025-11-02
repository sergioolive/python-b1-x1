from util_package.text_manager import *

def is_palindrome_word(text):
    """ funció per saber un text és palindrom o no

        Paràmetres:
        - text: text a saber si és palindrom o no

        Retorna:
        True si el text és palindrom
        False si el text no és palindrom
    """

    leng=len(text)

    # casos extems on no cal recursivitat
    if leng==1 or leng==0:
        return True

    # mirem si la longitud del text passat és parell o senar)
    if len(text) % 2 == 0:
        inici=0
        #indexem text fins leng-1 perque és zero based
        if text[inici]==text[leng-1]:
            #indica un possible palindrom perque l'inici i final son iguals
            #treiem la 1a i última posicio del text
            
            #tenim un possible palindrom, canviem el valor de resultat a veritat
            #tornar a cridar amb els següents caracters inici 1 i final leng-1
            xxresultat=is_palindrome_word(text[inici+1:len(text)-1])
            return xxresultat
        else:
            #els 2 caracters no son iguals per tant ja no és palindrom
            xresultat=False
            return xresultat
    else:
        # si és senar
        # convertim a minúscula perquè és el que demana el test
        if text[0].lower() == text[-1].lower():
            xresultat = True
            return is_palindrome_word(text[1:-1])
        else:
            xresultat = False
            return xresultat

def find_largest_word(text):
    """ funció per trobar la paraula més llarga

        Paràmetres:
        - text: text on buscar la paraula més llarga

        Retorna:
        - gran: tamany de la paraula més llarga trobada
    """

    temptext=""
    # llista temporal de paraules creades sense espais ni signes de puntuacio
    templlista=[]

    # recorrem tot el text, creant una cadena de caracters diferents d'espais i sense signes de puntuacio
    for caracter in text:
        if not is_space(caracter) and not is_newline(caracter):
            temptext=temptext+caracter
        else:
            # una vegada tenim la paraula "neta", l'afegim a la llista temporal i sense signes de puntuacio
            templlista.append(remove_punctuation_marks(temptext))
            #netegem la variable temporal, per començar amb una nova paraula
            temptext=""

    # afegim la ultima paraula no tractada dins el bucle
    templlista.append(remove_punctuation_marks(temptext))

    # eliminem duplicat convertint al tipus de dada set, que esborra duplicats automaticament
    print(templlista)
    setsenseduplicats=set(templlista)
    print(setsenseduplicats)

    # podem reutilitzar la mateixa llista temporal
    templlista=list(setsenseduplicats)

    # el mes gran es ..., busquem com a clau la longitud de la paraula
    gran = max(templlista, key=len)
    print(gran)
    # retornem l'ultim element que serà el més gran
    return gran

def count_palindrome_words(text): 
    """ funció per comptar la quantitat de palindroms que conté un text

        Paràmetres:
        - text: text on buscar els palindroms

        Retorna:
        - palindrom_counter: número de palindroms trobats
    """

    palindrom_counter=0
    temptext=""
    for caracter in text:
        if not is_space(caracter) and not is_newline(caracter):
#        if not is_newline(caracter):
            temptext=temptext+caracter
        else:
            # hem construit una paraula i mirem si es palindrom
#            if len(temptext)==0:
#                return 0
            temptext2 = remove_punctuation_marks(temptext)
#            if temptext2 != '':
            if len(temptext2) > 2:
                if is_palindrome_word(temptext2):
                    palindrom_counter +=1
            # netegem la variable temporal de la paraula construida, per començar amb la següent iteració del bucle
            temptext=""

    # si temptext no acaba en " ", hem de tornar a comprobar si és palindrom o no
    if temptext!="":
        temptext2 = remove_punctuation_marks(temptext)
        if len(temptext2) > 2:
            if is_palindrome_word(temptext2):
                palindrom_counter +=1

    return palindrom_counter

def find_size_largest_sentence(text, filter): 
    """ funció per trobar el tamany de la sentència més llarga donat un 
        filtre d'entrada

        Paràmetres:
        - text: text on estan les paraules a buscar
        - filter: filtre o text a buscar dins la paraula

        Retorna:
        - len(tempelement): longitud de la paraula que conté el filtre
    """

    # comprobem si hi ha text
    if len(text)==0:
        raise Exception ("Sentencia buida")
    
    # llençar excepció del tipus ValueError
    tempsentence=""
    tempset=set()

    # construim la sentencia fins trobar el primer salt de linea amb la funcio is_newline
    for caracter in text:
        if not is_newline(caracter):
            tempsentence=tempsentence+caracter
        else:
            tempset.add(tempsentence)
            # reiniciem valor
            tempsentence=""
    # si la sentencia passada com a parametre no conté \n 
    # també fem la comprobació entenent que només hi ha 1 sentencia i s'aplica la resta 
    # d'algorisme igualment
    if len(tempset)==0:
        tempset.add(tempsentence)

    # per cada sentencia trobada, apliquem el filtre passat com a parametre
    # busquem la sentencia més gran
    tamanysentencia=0
    max=0
    for element in tempset:
        if filter in element:
            tamanysentencia=len(element)
            if tamanysentencia > max:   
                max = tamanysentencia

    if max == 0:
        raise ValueError ("La sentencia no conté el filtre a buscar")
    
    return max
   
# El codi només s'executa quan si llencem el codi directament, no des de el pytest
if __name__ == "__main__":

    find_size_largest_sentence(TEXT, "paws")
    #find_size_largest_sentence(TEXT, "Texto No existe")
    find_largest_word(TEXT)
    is_palindrome_word("Ababa")
    count_palindrome_words(TEXT)
    count_palindrome_words("civic, radar, level, rotor, kayak, madam, and refer.")
    count_palindrome_words(" Kayak; deified; Rotator; Repaper; deed; peep; wOw; nOOn; cIvic; racecar; lEvEl; mom; bird rib.")
    count_palindrome_words("The is no palindrome\nAta; Aviva; Azuza; Apa; Afromorfa")
    count_palindrome_words("a r e r\nAta; Azuza; Apa; aa rr")

    ##################################################################################################################

    # tests per find_size_largest_sentence(text, filter): 
    textlist=[
        "Hola, Pep.\n¿Cómo estás, amigo?\n",
        "Les funcions descrites a l'apartat anterior formen part del mòdul anomenat 'text_manager.py', per tant, cal importar aquestes al mòdul 'ejb1_x1_main.py', mòdul principal en què desenvoluparàs la solució. \nEn aquest exercici utilitzaràs la variable TEXT de tipus cadena de caràcters (definida al mòdul text_manager), la qual serà emprada en cadascuna de les següents funcions com a paràmetre. Els mètodes que es demana desenvolupar són: \nfind_largest_word(text): Un mètode que permeti detectar la paraula més llarga d’un text. Aquest mètode ha de tornar com a resultat una cadena de caràcters corresponent a la paraula més llarga. En avaluar la paraula no ha de contenir signes de puntuació.",
        ]
    filter="a"
    try:
        for text in textlist:
            print(f"El text: {text} amb el filtre: {filter} conté una sentencia de: ",find_size_largest_sentence(text, filter), " caracters")
    except ValueError as e:
        print(f"Hi ha hagut una excepció de valor: {e}")    
    except Exception as e:
        print(f"Hi ha hagut un error: {e}")

    # tests per count_palindrome_words(text): 
    textlist=[
        "appa appa aaa ",
        "appa appa aaa",
        ]
    for text in textlist:
        print(f"El text: {text} conté: ",count_palindrome_words(text), "palindrom/s")

    # tests per find_largest_word(text):
    textlist=[
        "...test ...test1...",
        ".,.:",
        "...test .",
        "...aaa ,,,aa a :: ...aaa...aaa ,,,aa a :: ...aaa...aaa ,,,aa a :: ...aaa...aaa ,,,aa a :: ...aaa",
        "findlargestwordtext: Un mètode que permeti ",
        ]
    for text in textlist:
        print(f"El text original era: {text} el retornat es: ",find_largest_word(text))


    # tests per remove_punctuation_marks
    textlist=[
        "",
        ".,.:",
        "test. un altre test: ,,",
        "\n",
        ]
    for cad in textlist:
        print(f"El text original era: {cad} el retornat es: ", remove_punctuation_marks(cad))


    # tests per is_space
    textlist=[
        " ",
        " a",
        " a ",
        "\n",
        ]
    for element in textlist:
        print(f"El caracter \"{element}\" es espai: ", is_space(element))

    #tests per is_newline
    textlist=[
        "\n",
        "a\n",
        "",
        "aaa",
        "\n\n\n",
        ]
    for element in textlist:
        print(f"El caracter \"{element}\" es nova línea: ", is_newline(element))

    # tests per is_palindrome_word 
    textlist=[
        "",
        "a",
        "aa",
        "aaa",
        "aba",
        "abcba",
        "a a",
        "apa apa appa",
        "racecar",
        "\n",
        "a man a plan a canal panama",
        ]
    for element in textlist:
        TEXT2=element
        print(f"El resultat pel text: {TEXT2} és: ",is_palindrome_word(TEXT2))
