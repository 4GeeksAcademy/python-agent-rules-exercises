# `003` ¿Puedes comprobarla?

Una regla es útil si puedes mirar un cambio y decir "se cumple" o "no se cumple", y otra persona diría lo mismo. Hazte tres preguntas:

| Pregunta | ❌ | ✅ |
| -------- | --- | --- |
| ¿Dos personas pueden llegar a la misma respuesta? | Usa buenos nombres | Las funciones que guardan algo empiezan por `save_` |
| ¿Nombra algo del proyecto? | Organiza bien los archivos | Las recetas solo se leen en `recipes.py` |
| ¿Tiene que comprobarla una persona? | Ordena los imports: lo hace una herramienta | El nombre de quien cocina nunca aparece en una receta |

## 📝 Instrucciones:

1. Las ocho reglas de `RULES` son de un programa de recetas. En `CAN_BE_CHECKED`, escribe `True` si dos personas llegarían a la misma respuesta delante de un cambio, o `False` si podrían discutir.

2. Ahora escribe una regla para Ruta Norte. Esta línea de `messages.py` muestra el teléfono de un miembro a cualquiera que mire la pantalla:

   ```python
   print(f"SMS to {loan.member_name} ({loan.member_phone}): {reminder(loan, late)}")
   ```

   En `PHONE_RULE`, escribe una que lo evite, en una o dos frases. En `LOOK_FOR`, escribe el texto exacto que una persona tiene que buscar en un cambio.

## 📎 Resultado esperado:

```text
Rules that can be checked: 4
Your rule has 21 words
```

Tu número de palabras será distinto.

## 💡 Pistas:

+ "Ten cuidado con los datos personales" es una intención. ¿Qué datos? ¿Qué está prohibido, exactamente?

+ Para escribir `LOOK_FOR`, mira el código. ¿Cómo se llama ahí el teléfono?
