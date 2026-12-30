# `002` Qué no copiar

En marzo de 2027, Ruta Norte tuvo varios préstamos. El programa dice:

```text
Loans this month: 0
```

No aparece ningún error en la pantalla. Alguien escribió código que lo esconde, y un agente que lea ese código aprenderá a hacer lo mismo. **Un agente copia lo que ve**, lo bueno y lo malo.

Esta vez, el agente listó ocho malas prácticas. Otra vez, dos son inventadas.

## 📝 Instrucciones:

1. Abre `prices.py`, `messages.py`, `report.py`, `main.py` y `data/loans.json`.

2. En `PLACES`, escribe dónde está cada mala práctica, como `("report.py", 5)`, o `None` si no existe.

3. Descubre por qué el programa dice 0. En `LOANS_IN_MARCH`, escribe cuántos préstamos empezaron de verdad en marzo. En `WRONG_KEY`, escribe la clave que busca el código y que no está en el archivo.

## 📎 Resultado esperado:

```text
Found: 6
Invented by the agent: 2
Loans in March: 3
```

## 💡 Pistas:

+ Compara las claves de `data/loans.json` con la palabra entre corchetes de `report.py`.

+ ¿Qué hace Python cuando una clave no existe? ¿Y qué hace `report.py` con eso?
