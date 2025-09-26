import hashlib

iin = "031223550525"   

iin_int = str(iin)    
num = 0

nulli = '00'
while True:
    value = f"{iin_int} + {num}"               # сложение
    h = hashlib.sha256(value.encode()).hexdigest()
    if h.startswith(nulli):
        print(f"Найдено: {iin} + {num} = {value}")
        print(f"SHA256: {h}")
        break
    num += 1