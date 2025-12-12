import oracledb
import sys

# Configuración de conexión
DB_USER = "system"
DB_PASS = "Oracle123"
DB_DSN  = "localhost:1521/XE"   # ajusta si usaste otro puerto/service

def get_connection():
    return oracledb.connect(user=DB_USER, password=DB_PASS, dsn=DB_DSN)

def listar_sucursales():
    con = get_connection()
    cur = con.cursor()
    cur.execute("SELECT idsucursal, nombresucursal, ciudadsucursal, activos, region FROM sucursal_global")
    rows = cur.fetchall()
    print("Sucursales:")
    for r in rows:
        print(r)
    cur.close()
    con.close()

def insertar_sucursal():
    con = get_connection()
    cur = con.cursor()
    p_id = input("ID sucursal: ")
    p_nombre = input("Nombre: ")
    p_ciudad = input("Ciudad: ")
    p_activos = float(input("Activos: "))
    p_region = input("Region (A o B): ").upper()
    try:
        cur.callproc("insert_sucursal_p", [p_id, p_nombre, p_ciudad, p_activos, p_region])
        con.commit()
        print("Sucursal insertada.")
    except Exception as e:
        print("Error:", e)
    cur.close()
    con.close()

def actualizar_sucursal():
    con = get_connection()
    cur = con.cursor()
    p_id = input("ID sucursal a actualizar: ")
    p_nombre = input("Nuevo nombre: ")
    p_ciudad = input("Nueva ciudad: ")
    p_activos = float(input("Nuevos activos: "))
    try:
        cur.callproc("update_sucursal_p", [p_id, p_nombre, p_ciudad, p_activos])
        con.commit()
        print("Sucursal actualizada.")
    except Exception as e:
        print("Error:", e)
    cur.close()
    con.close()

def borrar_sucursal():
    con = get_connection()
    cur = con.cursor()
    p_id = input("ID sucursal a borrar: ")
    try:
        cur.callproc("delete_sucursal_p", [p_id])
        con.commit()
        print("Sucursal eliminada.")
    except Exception as e:
        print("Error:", e)
    cur.close()
    con.close()

def listar_prestamos():
    con = get_connection()
    cur = con.cursor()
    cur.execute("SELECT noprestamo, idsucursal, cantidad FROM prestamo_global")
    rows = cur.fetchall()
    print("Préstamos:")
    for r in rows:
        print(r)
    cur.close()
    con.close()

def insertar_prestamo():
    con = get_connection()
    cur = con.cursor()
    p_nop = input("No. préstamo: ")
    p_ids = input("ID sucursal: ")
    p_cant = float(input("Cantidad: "))
    try:
        cur.callproc("insert_prestamo_p", [p_nop, p_ids, p_cant])
        con.commit()
        print("Préstamo insertado.")
    except Exception as e:
        print("Error:", e)
    cur.close()
    con.close()

def actualizar_prestamo():
    con = get_connection()
    cur = con.cursor()
    p_nop = input("No. préstamo a actualizar: ")
    p_cant = float(input("Nueva cantidad: "))
    try:
        cur.callproc("update_prestamo_p", [p_nop, p_cant])
        con.commit()
        print("Préstamo actualizado.")
    except Exception as e:
        print("Error:", e)
    cur.close()
    con.close()

def borrar_prestamo():
    con = get_connection()
    cur = con.cursor()
    p_nop = input("No. préstamo a borrar: ")
    try:
        cur.callproc("delete_prestamo_p", [p_nop])
        con.commit()
        print("Préstamo eliminado.")
    except Exception as e:
        print("Error:", e)
    cur.close()
    con.close()

def menu():
    while True:
        print("\n--- MENÚ BANCO DISTRIBUIDO ---")
        print("1. Listar sucursales")
        print("2. Insertar sucursal")
        print("3. Actualizar sucursal")
        print("4. Borrar sucursal")
        print("5. Listar préstamos")
        print("6. Insertar préstamo")
        print("7. Actualizar préstamo")
        print("8. Borrar préstamo")
        print("0. Salir")
        opcion = input("Opción: ")
        if opcion == '1':
            listar_sucursales()
        elif opcion == '2':
            insertar_sucursal()
        elif opcion == '3':
            actualizar_sucursal()
        elif opcion == '4':
            borrar_sucursal()
        elif opcion == '5':
            listar_prestamos()
        elif opcion == '6':
            insertar_prestamo()
        elif opcion == '7':
            actualizar_prestamo()
        elif opcion == '8':
            borrar_prestamo()
        elif opcion == '0':
            print("Saliendo...")
            sys.exit(0)
        else:
            print("Opción no válida.")

if __name__ == '__main__':
    menu()
