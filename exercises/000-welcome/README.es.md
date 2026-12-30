# `000` Te damos la bienvenida a Reglas para agentes

¡Nos entusiasma mucho tenerte aquí! 🎉

**Ruta Norte** es una biblioteca de bicis: sus miembros se llevan una durante una semana y después la devuelven. Su programa lo escriben personas voluntarias, y desde el mes pasado las ayuda un agente de programación.

Un agente empieza cada conversación sin saber nada del proyecto. Por eso existe un archivo llamado `AGENTS.md`, que el agente lee antes de trabajar. Cada vez que el agente hacía algo raro, alguien añadía una regla. Ahora hay **40**, y Vera, que coordina al grupo, tiene un problema:

> "La regla 3 dice que los precios van en céntimos. La 8 dice que van en euros. Hay una que le pide al agente que llame Capitán a alguien. ¡Y el agente sigue haciendo cosas que no queremos!
>
> No necesito más reglas. Necesito **unas pocas que sean verdad y que pueda comprobar**. Si llega un cambio, quiero leer la regla, mirar el cambio y decir: se cumple o no se cumple."

| | Regla | ¿Puedes comprobarla? |
| --- | --- | --- |
| ❌ | Escribe código limpio | No. Cada persona entiende una cosa |
| ❌ | Trata bien las fechas | No. ¿Qué es "bien"? |
| ✅ | Los préstamos reciben la fecha como `today`. Nunca llaman a `date.today()` | Sí. Buscas `date.today()` en el cambio |

La tercera no sale de la imaginación de nadie. Sale de **leer el código**: algo que el proyecto ya hace bien y tiene que continuar, o algo que hace mal y no debería repetirse.

## ¿Qué vas a practicar?

| Ejercicios | Qué practicas |
| ---------- | ------------- |
| `001-002` | Leer un programa y comprobar lo que un agente dice de él |
| `003` | Distinguir una regla que se puede comprobar de una que no |
| `004-007` | Pasar de 40 reglas a las pocas que valen la pena |
| `008` | Aplicar las reglas a un cambio que preparó un agente |

## Cómo trabajar cada ejercicio

1. Lee las instrucciones y mira el resultado esperado.
2. Abre los archivos de Ruta Norte que están en la carpeta del ejercicio. **No los cambies.**
3. Escribe tu respuesta en `app.py`.
4. Haz clic en **Run** para ejecutarlo y en **Test** para comprobarlo. Repite hasta que pasen todos los tests.

No necesitas clave ni Internet. Cuando un ejercicio te pide una regla, puedes escribirla en español o en inglés. Los tests comprueban su forma, pero no saben si es buena. La solución muestra una buena respuesta, no la única.

⚠️ **IMPORTANTE:** El agente puede proponer y escribir. Tú decides, lees cada cambio, lo compruebas y respondes por él. Escribe primero tu respuesta y después pídele que la cuestione.

Haz clic en **Next →** en la esquina superior derecha cuando quieras empezar.
