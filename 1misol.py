def harf_soni(matn, harf):
    sanoq=0
    for i in matn:
        if i==harf:
            sanoq+=1
    return sanoq
print(harf_soni("assalom", "s"))
