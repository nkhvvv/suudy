new_dict = {}
def dictionaries():
    word_dict = {
            "book":"书",
            "real estate":"房地产",
            "custody":"监禁，监护",
            "volumetric":"体积的",
            "opposite":"相反的",
            "biscuit":"饼干",
            "remote":"偏远的，边缘的",
            "query":"询问",
            "sociology":"社会学",
            "figure out":"想清楚，弄明白",
            "architecture":"建筑学"
    }
    return word_dict
def refer(words):
    word = dictionaries()
    try:
         print(word[words])
    except Exception as e:
        print("该单词还未被收录",e)
def cn_to_en(words):
    word = dictionaries()
    for k,v in word.items():
        if v not in word:
            new_dict[v] = []
        new_dict[v].append(k)
    try:
        print(new_dict[words])
    except Exception as e:
        print("单词未被收录")
def add_words(word_dict,key,value):
    if key not in word_dict:
        word_dict[key] = value
        print(word_dict)
        return word_dict
    else:
        print("单词已存在")
if __name__ == "__main__":
    kdy = input("key")
    va = input("value")
    word_dict = dictionaries()
    add_words(word_dict,kdy,va)
    word_dict = dictionaries()
    print(word_dict)
    print(dictionaries())
    # refer(  words = input("输入要查询的单词")) 
    # cn_to_en(  words = input("输入要查询的单词")) 
    
    