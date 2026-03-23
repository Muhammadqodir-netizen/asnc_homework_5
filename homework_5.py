#1_topshiriq
import asyncio
async def main():
    password="Triple035Rahmat0725"
    i = 0
    new_password = ""
    while i < len(password):
        if password[i].isalpha():
            new_password += password[i]
        i += 1
    return new_password
print(asyncio.run(main()))

#2_topshiriq
async def main():
    matn = "Assalomu alekum"
    new_matn = ""
    if len(matn)>10:
        i=0
        while i<len(matn):
            if len(new_matn)<10:
                new_matn+=matn[i]
            else:
                break
            i += 1
    return new_matn
print(asyncio.run(main()))

#3_topshiriq
async def main():
    name = "Triple035"
    i=0
    new_name=""
    while i<len(name):
        if name[i].isalpha():
            new_name+=name[i]
        i+=1
    return new_name
print(asyncio.run(main()))

#4_topshiriq
async def main():
    matn="WeLCome To OUr gRoUp"
    new_matn=""
    i=0
    while i < len(matn):
        if matn[i]==" ":
            i+=1
            continue
        elif matn[i].isupper():
            new_matn+=matn[i].lower()
        else:
            new_matn+=matn[i]
        i+=1
    return new_matn
print(asyncio.run(main()))

#5_topshiriq
async def main():
    matn = "WeLCome To OUr gRoUp"
    new_matn=""
    i=0
    while i<len(matn):
        if matn[i].lower() in "aeuio":
            new_matn+=matn[i]
        i+=1
    return new_matn
print(asyncio.run(main()))

#6_topshiriq
async def main():
    word = "abdubashar"
    i = 0
    while i < len(word) - 1:
        if word[i:i+2] in ["ab", "ba"]:
            word = word.replace("ab", "#")
            word = word.replace("ba", "#")
        i += 1
    return word
print(asyncio.run(main()))

#7_topshiriq
matn = "123456"
if matn.isdigit():
    new_matn = ""
    i = len(matn) - 1
    while i >= 0:
        new_matn += matn[i]
        i -= 1
    print(new_matn)
else:
    print("faqat raqam emas")

#8_topshiriq
async def main():
    word="RahmaTriple"
    i=0
    new_word=""
    while i<len(word):
        if i==len(word)//2:
            i+=1
            continue
        else:
            new_word+=word[i]
        i+=1
    return new_word
print(asyncio.run(main()))

#9_topshiriq
async def main():
    name="MaLika"
    if name[-1].lower()=="a":
        return name.lower()
    else:
        return "Name a bilan tugamagan"
print(asyncio.run(main()))

#10_topshiriq
async def main():
    matn="We will win"
    i=0
    new_matn=""
    while i<len(matn):
        if matn[i].lower() in new_matn:
            i+=1
            continue
        else:
            new_matn+=matn[i].lower()
        i+=1
    return new_matn
print(asyncio.run(main()))

#11_topshiriq
word="aeuio"
if len(word)==5 and word in "aeuioi":
    print(word.upper())
else:
    print("Shartga mos emas")






















































