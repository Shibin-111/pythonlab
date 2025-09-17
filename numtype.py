value=input("Enter something:")
try:
    value=int(value)
except:
    try:
        value=float(value)
    except:
    try:
        value=complex(value)
    except:
        if value.lower()=="true":
            value=True
        elif value.lower()=="false":
            value=false
            print(value, " | Type:", type(value))

