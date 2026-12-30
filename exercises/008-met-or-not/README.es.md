# `008` ¿Se cumple o no?

Un agente preparó un cambio para Ruta Norte: ahora un miembro puede pedir más días. Tiene buena pinta, y su test pasa.

Este es el momento que Vera esperaba. En `new-rules.md` hay 12 reglas, las que se quedaron y algunas nuevas. En `change.diff` está el cambio. Las líneas que empiezan por `+` son las nuevas.

## 📝 Instrucciones:

1. Lee el cambio con las 12 reglas al lado.

2. En `RESULTS`, escribe `"met"` (se cumple) o `"not met"` (no se cumple) para las reglas 1 a 11. Una regla que el cambio no rompe es `"met"`. La regla 12 no se puede ver en un cambio, así que ya está respondida.

3. En `PROOFS`, escribe para cada regla que no se cumple su número y un trozo de la línea **nueva** que la rompe, copiado exactamente.

## 📎 Resultado esperado:

```text
Not met: 4
- Rule 2: ...
```

## 💡 Pistas:

+ Ve regla por regla, no línea por línea. En cada una, ¿qué tienes que buscar?

+ Solo cuentan las líneas que empiezan por `+`. Los errores antiguos no son parte de este cambio.

+ El test nuevo usa el año 2099. ¿Por qué necesitó el agente una fecha tan rara?
