# `005` Ya estaba dicho

Dos motivos para quitar una regla que es verdad:

- **Otra regla ya lo dice.** Si una cambia y la otra no, después se contradicen.
- **Una herramienta lo hace mejor.** `ruff` encuentra un import que nadie usa en menos de un segundo, y nunca se cansa. Una persona no debería comprobarlo, y el agente puede ejecutar la herramienta.

## 📝 Instrucciones:

1. En `old-rules.md`, encuentra las **5** reglas que repiten otra. En `REPEATED`, escribe el número de la regla que quitas y el número de la que ya lo dice: `{40: 15}` significaría "quito la 40, porque la 15 ya lo dice".

2. Cuando dos reglas dicen lo mismo, quédate con la que dice **más**.

3. En `TOOL`, escribe los números de las **4** reglas que `ruff` comprueba o arregla por su cuenta.

## 📎 Resultado esperado:

```text
Repeated: 5
A tool does it: 4
```

## 💡 Pistas:

+ Busca por temas: dinero, tests, estado y archivos. ¿Cuántas reglas hay en cada uno?

+ Tres reglas hablan de ejecutar los tests. Solo una dice el comando.

+ La regla 22 es vaga, así que ya la has quitado.
