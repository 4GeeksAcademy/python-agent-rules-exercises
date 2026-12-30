<!-- hide -->

# 🐍 Reglas para agentes que salen del código en 4Geeks Academy

> Por [@ehiber](https://github.com/ehiber) y [otros colaboradores](https://github.com/4GeeksAcademy/python-agent-rules-exercises/graphs/contributors) de [4Geeks Academy](https://4geeks.com/)

_These instructions are also available in [English](https://github.com/4GeeksAcademy/python-agent-rules-exercises/blob/main/README.md) :us:_

<!-- endhide -->

### 8 ejercicios autocorregidos

El archivo de reglas tiene 40, dos parejas se contradicen, y el agente sigue haciendo lo que no quieres. Aprende a leer un programa, a encontrar sus buenas y malas prácticas y a quedarte solo con las reglas que se pueden comprobar.

## ¿Qué vas a practicar?

| Ejercicios | Qué practicas |
| ---------- | ------------- |
| `001-002` | Leer un programa y comprobar lo que un agente dice de él |
| `003` | Distinguir una regla que se puede comprobar de una que no |
| `004-007` | Pasar de 40 reglas a las pocas que valen la pena |
| `008` | Aplicar las reglas a un cambio que preparó un agente |

- **Dificultad:** intermedia
- **Duración:** unas 3 horas
- **Antes de empezar:** necesitas funciones, clases, diccionarios y sets, y haber leído un cambio en Git.

No necesitas clave: los ejercicios no llaman a ningún modelo.

<!-- hide -->

## Instalación en un clic (recomendado)

Abre en [Codespaces](https://codespaces.new/?repo=4GeeksAcademy/python-agent-rules-exercises).

> Cuando VS Code esté abierto, LearnPack debería iniciar automáticamente. Si no ocurre, ejecuta `learnpack start` en la terminal.

## Instalación local

1. Asegúrate de tener instalados [Node.js](https://nodejs.org) 18+ y [Python](https://www.python.org) 3.15+.

2. Instala LearnPack, el plugin de Python y las herramientas de testing:

```bash
npm i @learnpack/learnpack -g && learnpack plugins:install @learnpack/python
pip3 install pytest==9.2.0 pytest-testdox==3.1.0 mock
```

3. Clona este repositorio e inicia los ejercicios:

```bash
git clone https://github.com/4GeeksAcademy/python-agent-rules-exercises.git
cd python-agent-rules-exercises
learnpack start
```

<!-- endhide -->

## ¿Cómo están organizados los ejercicios?

Cada carpeta de ejercicio contiene:

1. `README.md` / `README.es.md`: las instrucciones (inglés / español).
2. `app.py`: el código inicial. Escribes tu respuesta aquí.
3. Los demás archivos de la carpeta, como `loans.py` u `old-rules.md`: el programa y las reglas que lees. No los cambies.
4. `test.py`: los tests de evaluación automática. No necesitas abrirlo, pero puedes leerlo si te atascas.

Haz clic en **Run** para ejecutar tu `app.py` y en **Test** para evaluarlo.

## Colaboradores

Gracias a [todos los colaboradores](https://github.com/4GeeksAcademy/python-agent-rules-exercises/graphs/contributors). ¿Encontraste un error? [Abre un issue](https://github.com/4GeeksAcademy/python-agent-rules-exercises/issues/new).
