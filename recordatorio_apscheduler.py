from apscheduler.schedulers.background import BackgroundScheduler
import time, schedule

def crear_recordatorio(tarea):
    def recordatorio():
        print(f"Tienes que {tarea}")
    return recordatorio

opciones = {'1': 'Sacar a pasear al perro', '2': 'Descongelar el pollo', '3': 'Lavar los trastes'}
print("Elige una tarea para programar:")
for clave,tarea in opciones.items():
    print(f"{clave}. {tarea}")
eleccion = input('Escribe el numero de la tarea: ')
if eleccion in opciones:
    tarea = opciones[eleccion]

t = input('¿Cada cuántos segundos se va a repetir pa?: ')
t = int(t)


scheduler = BackgroundScheduler()
scheduler.add_job(crear_recordatorio(tarea),'interval',seconds=t)
scheduler.start()

try:
    while True:
        time.sleep(1)
except (KeyboardInterrupt, SystemExit):
    scheduler.shutdown()
