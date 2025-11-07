# criando um dicionário com gírias e seus significados 
meme_dict = {
            "CRINGE": "Algo vergonhoso ou constrangedor",
            "STALKEAR": "Investigar a vida de alguém online", 
            "VDD": "abreviação da palavra 'verdade'",
            "BISCOITAR": "postar algo apenas para chamar a atenção",
            "HATER": "pessoa que está constantemente criticando os outros",
            "VLW": "abreviação da palavra 'valeu'"
            }
word = input("Digite uma palavra moderna que você não entende (escreva todo a palavra em letras maiúsculas): ")

if word in meme_dict.keys():
    # o que devemos fazer se a palavra for encontrada?
   print(meme_dict[word]) 
else:
    # o que devemos fazer se a palavra não for encontrada?
   print("Essa palavra não foi encontrada no dicionário")
