# Bitácora del laboratorio
###
1. ¿Qué breakpoint colocaste y qué valores de `cantidad` y `_stock` observaste?

Puse el breakpoint justo en la línea donde se comparaba con el stock al hacer una venta. Al ir revisando las variables en el depurador en un caso donde se pedían más unidades de las que había, vi que sin un freno la resta dejaba el stock en -2, que es exactamente lo que salía en la terminal antes de corregirlo y eso no es posible.

2. ¿Cuál era la condición defectuosa de `inventario_con_error.py`? ¿Por qué permitía un stock negativo?
el error de direcciòn del signo que estaba como mayor en vez de como menor, l que hacia que se aceptaran compras mayores o iguales al stock que habìa.
3. ¿Cómo comprobaste que tu corrección funciona, incluido el caso límite de vender exactamente el stock?

Introduciendo datos dentro y fuera del rango, para ver que arrojaba al correr el programa

4. Describe una prueba pytest que falló, qué significó y cómo la resolviste.
cuando intente ejecutar, no me dejo, porque se me habia olvidado que tenia que descargar pytest o verificar si ya lo tenìa

5. ¿Qué hace `from producto import Producto` y desde qué carpeta ejecutaste el programa?

trae la clase Producto desde producto.py para poder usarla en otros archivos sin tener que copiarla otra vez
###