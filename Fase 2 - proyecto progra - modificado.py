# Universidad del Valle de Guatemala
# Algoritmos y Programación Básica
# Katherine Contreras, José Eduardo Montiel, Jeremy Harewood
# Fase 2 - Prototipado (versión mejorada)

from datetime import datetime
import json
import os
import time

ARCHIVO = "actividades.json"

class Planificador:
    def __init__(self):
        self.actividades = []
        self.cargar()

    def leer_int(self, msg, minimo=None, maximo=None):
        valido = False
        x = None
        while not valido:
            try:
                x = int(input(msg))
                if (minimo is not None and x < minimo) or (maximo is not None and x > maximo):
                    print("Número fuera de rango.")
                else:
                    valido = True
            except ValueError:
                print("Ingresa un número válido.")
        return x

    def leer_opcion(self, msg, opciones):
        opciones_norm = [o.lower() for o in opciones]
        seleccion = ""
        while seleccion.lower() not in opciones_norm:
            seleccion = input(msg).strip()
            if seleccion.lower() not in opciones_norm:
                print(f"Opción inválida. Debe ser: {', '.join(opciones)}")
        return opciones[opciones_norm.index(seleccion.lower())]

    def leer_fecha(self):
        fecha_valida = False
        f = None
        while not fecha_valida:
            s = input("Fecha (dd/mm/aaaa): ").strip()
            try:
                f = datetime.strptime(s, "%d/%m/%Y").date()
                fecha_valida = True
            except ValueError:
                print("Formato inválido. Ejemplo: 05/10/2025")
        return f

    def leer_hora_opcional(self):
        s = input("Hora (HH:MM, opcional, Enter para omitir): ").strip()
        if not s:
            return ""
        try:
            datetime.strptime(s, "%H:%M")
            return s
        except ValueError:
            print("Hora inválida. Se omitirá.")
            return ""

    def confirmar(self, msg="¿Confirmas? (S/N): "):
        return self.leer_opcion(msg, ["S","N"]) == "S"

    def pausar(self):
        input("Presiona Enter para continuar...")

    def guardar(self):
        data = [{**a, "fecha": a["fecha"].strftime("%Y-%m-%d")} for a in self.actividades]
        with open(ARCHIVO, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def cargar(self):
        if os.path.exists(ARCHIVO):
            with open(ARCHIVO, "r", encoding="utf-8") as f:
                data = json.load(f)
            self.actividades.clear()
            for a in data:
                a["fecha"] = datetime.strptime(a["fecha"], "%Y-%m-%d").date()
                self.actividades.append(a)

    def ordenar_por_fecha(self):
        return sorted(self.actividades, key=lambda x: (x["fecha"], x.get("hora","")))

    # ------------------ Funcionalidad ------------------
    def agregar_actividad(self):
        titulo = input("Actividad (tarea, clase o examen): ").strip()
        tipo = self.leer_opcion("Tipo [tarea/clase/examen]: ", ["tarea","clase","examen"])
        f = self.leer_fecha()
        h = self.leer_hora_opcional()
        prioridad = self.leer_int("Prioridad [1=Alta, 2=Media, 3=Baja]: ", 1, 3)
        self.actividades.append({
            "titulo": titulo or "(sin título)",
            "tipo": tipo,
            "fecha": f,
            "hora": h,
            "prioridad": prioridad,
            "estado": "pendiente"
        })
        print("La actividad ha sido agregada correctamente.")

    def mostrar_actividades(self):
        if not self.actividades:
            print("No hay actividades. Usa la opción 1 para agregar la primera")
            return
        print("Lista de actividades (ordenadas por fecha):")
        for i, a in enumerate(self.ordenar_por_fecha(), start=1):
            estado_txt = "Completada" if a["estado"] == "completada" else "Pendiente"
            hora_txt = f" {a['hora']}" if a["hora"] else ""
            print(f"{i}. {a['titulo']} · {a['tipo']} · {a['fecha']}{hora_txt} · P{a['prioridad']} · {estado_txt}")

    def seleccionar_indice(self):
        if not self.actividades:
            print("No hay actividades.")
            return None
        self.mostrar_actividades()
        idx = self.leer_int("Ingresa el número de la actividad: ", 1, len(self.actividades))
        seleccion = self.ordenar_por_fecha()[idx - 1]
        return self.actividades.index(seleccion)

    def eliminar_actividad(self):
        idx = self.seleccionar_indice()
        if idx is None: 
            return
        a = self.actividades[idx]
        print(f"Vas a eliminar: {a['titulo']} ({a['tipo']} {a['fecha']})")
        if self.confirmar("¿Seguro que deseas eliminar la actividad? (S/N): "):
            self.actividades.pop(idx)
            print("La actividad ha sido eliminada correctamente.")
        else:
            print("Operación cancelada.")

    def marcar_completada(self):
        idx = self.seleccionar_indice()
        if idx is None:
            return
        self.actividades[idx]["estado"] = "completada"
        print("Tu actividad ha sido completada.")

    def cuenta_regresiva(self, duracion, unidad, mensaje):
        factor = 60 if unidad == "min" else 1
        for s in range(duracion * factor, 0, -1):
            print(f" {mensaje}: {s//factor:02d}:{s%factor:02d}" if factor>1 else f" {mensaje}: {s}s", end="\r")
            time.sleep(1)
        print()

    def temporizador_pomodoro(self):
        print("--- Temporizador Pomodoro ---")
        ciclos = self.leer_int("Número de ciclos (estudio+descanso): ", 1, 20)
        unidad = self.leer_opcion("Unidad de tiempo [min/seg]: ", ["min", "seg"])
        foco = self.leer_int(f"Duración de estudio en {unidad}: ", 1, 120)
        descanso = self.leer_int(f"Duración de descanso en {unidad}: ", 1, 60)

        for j in range(1, ciclos + 1):
            print(f"Ciclo {j}/{ciclos} - Estudio")
            self.cuenta_regresiva(foco, unidad, "Estudio")
            print("¡El tiempo ha terminado! Tómate un descanso.")
            self.cuenta_regresiva(descanso, unidad, "Inicia tu descanso...")
            print("¡El tiempo de descanso ha terminado!")
        print("Temporizador finalizado")

    # ------------------ Menú ------------------
    def mostrar_menu(self):
        print("--- PLANIFICADOR DE ACTIVIDADES ---")
        print("1. Agregar actividad")
        print("2. Mostrar actividades")
        print("3. Eliminar actividad")
        print("4. Marcar como completada")
        print("5. Temporizador Pomodoro")
        print("6. Guardar")
        print("7. Salir")

    def ejecutar(self):
        opcion = 0
        while opcion != 7:
            self.mostrar_menu()
            opcion = self.leer_int("Selecciona una opción: ", 1, 7)

            if opcion == 1:
                self.agregar_actividad()
            elif opcion == 2:
                self.mostrar_actividades()
            elif opcion == 3:
                self.eliminar_actividad()
            elif opcion == 4:
                self.marcar_completada()
            elif opcion == 5:
                self.temporizador_pomodoro()
            elif opcion == 6:
                self.guardar()
                print("Los datos han sido guardados con éxito.")
            elif opcion == 7:
                if self.confirmar("¿Guardar antes de salir? (S/N): "):
                    self.guardar()
                    print("Los datos han sido guardados con éxito.")
                print("Saliendo... ¡Éxitos en tus estudios!")
                return
            self.pausar()


if __name__ == "__main__":
    app = Planificador()
    app.ejecutar()
