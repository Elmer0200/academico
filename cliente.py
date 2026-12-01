import requests

URL = "https://academico-qho1.onrender.com"
#agregando
# =====================================
# 1. INICIAR SESION
# =====================================
print("BIENVENIDO AL SISTEMA")

email = input("Ingrese e-mail: ")  # "ronald06agus@gmail.com"
psw = input("Contraseña: ")        # "250512"

#Ingrese e-mail: quispeponce@unap.edu.co   
#Contraseña: 250482

respuesta = requests.post(
    f"{URL}/login",
    json={
        "email": email,
        "psw": psw
    }
)

if respuesta.status_code != 200:
    print("Error:", respuesta.json().get("detail", respuesta.text))
    exit()

token = respuesta.json()["access_token"]
print("\nINICIO DE SESION EXITOSO")

# =====================================
# 2. CONFIGURAR TOKEN
# =====================================
headers = {
    "Authorization": f"Bearer {token}"
}

# =====================================
# 3. CONSULTAR DATOS DEL USUARIO
# =====================================
respuesta = requests.get(
    f"{URL}/mi-usuario",
    headers=headers
)

print("\nDATOS DEL USUARIO:")
print(respuesta.json())

# =====================================
# 4. CONSULTAR PROMEDIO
# =====================================
respuesta = requests.get(
    f"{URL}/mi-promedio",
    headers=headers
)

datos_promedio = respuesta.json()
print("\nPROMEDIO DEL CURSO:")
print(f"  - Promedio = {datos_promedio['promedio']}")

# =====================================
# 5. CONSULTAR NOTAS
# =====================================
respuesta = requests.get(
    f"{URL}/mis-notas",
    headers=headers
)

datos_notas = respuesta.json()
print("\nRESUMEN DE RENDIMIENTO:")
print(f"  - Nota U-I: {datos_notas['U_I']}")
print(f"  - Nota U-II: {datos_notas['U_II']}")
print(f"  - Nivel: {datos_notas['nivel']}")
print(f"  - Retroalimentacion: {datos_notas['obsv']}")
print(f"  - Percentil: {datos_notas['percentil']}")


@app.get("/desarrollado-por")
def desarrollado_por():
    return {
        "desarrollado_por": "ELMER GABRIEL QUISPE PONCE"
    }