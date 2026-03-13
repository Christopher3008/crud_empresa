from time import sleep
from src.datos import empresas, guardar_datos
from src.utils import pausa, titulo, limpiar
from src.decoradores import pantalla

# ──────────────────────────────────
# REGISTRAR EMPRESA
# ──────────────────────────────────
@pantalla("REGISTRAR EMPRESA")
def registrar_empresa():
    ruc = input("Ingrese RUC: ").strip()
    
    if ruc in empresas:
        print("⚠️ Ya existe una empresa registrada con ese RUC.")
        return
    
    razon_social = input("Ingrese Razón Social: ").strip()
    direccion = input("Ingrese Dirección: ").strip()
    
    empresas[ruc] = {
        "razon_social": razon_social,
        "direccion": direccion
    }
    
    print("✅ Empresa registrada correctamente.")

# ──────────────────────────────────
# MOSTRAR EMPRESAS
# ──────────────────────────────────
@pantalla("MOSTRAR EMPRESAS")
def mostrar_empresas():
    if not empresas:
        print("No hay empresas registradas.")
        return
    
    for ruc, info in empresas.items():
        print(f"RUC : {ruc}")
        print(f"RAZON SOCIAL : {info['razon_social']}")
        print(f"DIRECCIÓN : {info['direccion']}")
        print("*" * 50)

# ──────────────────────────────────
# ACTUALIZAR EMPRESA
# ──────────────────────────────────
@pantalla("ACTUALIZAR EMPRESA")
def actualizar_empresa():
    ruc = input("Ingrese RUC de la empresa a actualizar: ").strip()
    
    if ruc not in empresas:
        print("⚠️ No existe una empresa registrada con ese RUC.")
        return
    
    print("Datos actuales:")
    print(f"Razón Social: {empresas[ruc]['razon_social']}")
    print(f"Dirección: {empresas[ruc]['direccion']}")
    
    nueva_razon = input("Ingrese nueva Razón Social (dejar vacío para no cambiar): ").strip()
    nueva_direccion = input("Ingrese nueva Dirección (dejar vacío para no cambiar): ").strip()
    
    if nueva_razon:
        empresas[ruc]["razon_social"] = nueva_razon
    if nueva_direccion:
        empresas[ruc]["direccion"] = nueva_direccion
    
    print("✅ Empresa actualizada correctamente.")

# ──────────────────────────────────
# ELIMINAR EMPRESA
# ──────────────────────────────────
@pantalla("ELIMINAR EMPRESA")
def eliminar_empresa():
    ruc = input("Ingrese RUC de la empresa a eliminar: ").strip()
    
    if ruc not in empresas:
        print("⚠️ No existe una empresa registrada con ese RUC.")
        return
    
    confirmacion = input(f"¿Está seguro de eliminar la empresa con RUC {ruc}? (s/n): ").lower()
    if confirmacion == "s":
        del empresas[ruc]
        print("✅ Empresa eliminada correctamente.")
    else:
        print("❌ Operación cancelada.")

# ──────────────────────────────────
# MENÚ PRINCIPAL
# ──────────────────────────────────
def menu_principal():
    while True:
        limpiar()
        titulo("CRUD DE EMPRESAS")
        print("""
            [1] REGISTRAR EMPRESA
            [2] MOSTRAR EMPRESAS
            [3] ACTUALIZAR EMPRESA
            [4] ELIMINAR EMPRESA
            [5] SALIR
        """)
        
        try:
            opcion = int(input("INGRESE OPCIÓN : "))
        except ValueError:
            print("⚠️ Debe ingresar un número válido.")
            pausa()
            continue
        
        if opcion == 1:
            registrar_empresa()
            pausa()
        elif opcion == 2:
            mostrar_empresas()
            pausa()
        elif opcion == 3:
            actualizar_empresa()
            pausa()
        elif opcion == 4:
            eliminar_empresa()
            pausa()
        elif opcion == 5:
            guardar_datos(empresas)
            limpiar()
            titulo("SALIENDO DEL SISTEMA...")
            print("Datos guardados en empresas.csv")
            sleep(2)
            break
        else:
            print("⚠️ Opción no válida.")
            pausa()