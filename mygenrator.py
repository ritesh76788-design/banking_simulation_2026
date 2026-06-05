import random

def generate_captcha():
    d = list(range(10))
    ds = list(map(str, d))   # numbers ko string banaya

    a = [chr(i) for i in range(65, 91)]


    li_d = random.choices(ds, k=2)
    li_a=random.choices(a,k=2)

    li_cap=li_a+li_d
    cap=' '.join(li_cap)
    random.shuffle(li_cap)
    
    return cap

print(generate_captcha())


def generate_password():
    d = list(range(10))
    ds = list(map(str, d))   # numbers ko string banaya

    a = [chr(i) for i in range(65, 91)]


    li_d = random.choices(ds, k=3)
    li_a=random.choices(a,k=3)

    li_cap=li_a+li_d
    
    random.shuffle(li_cap)
    pwd=''.join(li_cap)
    
    return pwd

print(generate_captcha())