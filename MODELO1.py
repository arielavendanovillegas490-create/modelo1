# 1. NUESTROS DATOS (Comentarios en una publicación)
# Hemos incluido una mezcla de comentarios amables, spam y algunos con palabras prohibidas.
comentarios_nuevos = [
    "¡Me encanta este video! Muchas gracias por compartirlo.",
    "Eres un completo idiota, bórrate de internet.",
    "Por favor, vayan a mi perfil y compren criptomonedas falsas, es una estafa.",
    "Qué buena explicación, me sirvió muchísimo para mi tarea.",
    "No soporto a la gente de este canal, son todos unos tontos."
]

# 2. NUESTRO MODELO (Palabras prohibidas por la comunidad)
# Definimos la lista de palabras clave que el moderador debe detectar.
palabras_toxicas = ["idiota", "estafa", "tontos", "basura", "odioso"]

def modelo_ia_moderador(comentario):
    comentario_minuscula = comentario.lower()
    
    # El modelo busca si hay lenguaje ofensivo
    for palabra in list(palabras_toxicas):
        if palabra in comentario_minuscula:
            return "BLOQUEADO (Tóxico)" # Predicción 1
            
    return "APROBADO (Seguro)" # Predicción 2

# 3. EVALUACIÓN Y PREDICCIÓN
print("--- MODERADOR DE REDES SOCIALES ---")
for i, comentario in enumerate(comentarios_nuevos, 1):
    prediccion = modelo_ia_moderador(comentario)
    print(f"Comentario {i}: '{comentario}' -> ESTADO: {prediccion}")
    
