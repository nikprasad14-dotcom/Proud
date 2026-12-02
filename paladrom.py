phrase_1 = "race car" #input("") 

def space_del(word_Seq : float):
    word_no_space = ""
    for i in range(len(word_Seq)):
        if word_Seq[i] !=" ":
            word_no_space += word_Seq[i]
    return word_no_space

def paladrom(word_no_space:float):
    word_backwards =""
    for i in range(len(word_no_space) , 0 , -1):
        word_backwards += word_no_space[i-1]
    return(word_backwards)

if space_del(phrase_1) == paladrom(space_del(phrase_1)):
    print("vaild")
else:
    print("invalid")
