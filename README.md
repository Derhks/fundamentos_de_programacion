# Fase 5 - Evaluación Final POA: promoción en el menú de un restaurante
 
Solución en Python del **Problema 2** del *Anexo 4 - Banco de problemas - Fase 5* del curso **Fundamentos de Programación (213022)** de la Universidad Nacional Abierta y a Distancia (UNAD).
 
## Estudiante
 
- **Nombre:** Julián Fernando Sandoval Vargas
- **Grupo:** 213022_133
- **Programa:** Ingeniería en Inteligencia Artificial y Ciencia de Datos
- **Centro:** CEAD Curumaní
- **Tutora:** Jennifer Karina Salgado Vivas
 
## Descripción
 
El menú se guarda en una matriz en la que cada fila tiene el nombre del producto, su categoría y su precio base. El programa aplica un 15 % de descuento a los productos de la categoría «Platos fuertes» cuyo precio base es mayor que $30.000; los demás productos conservan su precio. Luego muestra el precio inicial y el precio final de cada producto, y cuántos productos recibieron el descuento.
 
## Funciones
 
- `calcular_precio_final(producto)`: recibe una fila de la matriz y devuelve el nombre, el precio base y el precio final del producto.
- `mostrar_reporte(menu)`: recorre la matriz con un ciclo `for`, muestra el resultado de cada producto y cuenta cuántos tienen descuento.
 
## Requisitos
 
- Python 3.10 o superior.
 
## Ejecución
 
```bash
python promocion.py
```
 
## Salida esperada
 
```
Lomito pimienta | Precio inicial: $39,200.00 | Final: $33,320.00 (15% desc.)
Pollo hindú | Precio inicial: $31,900.00 | Final: $27,115.00 (15% desc.)
Limonada de panela | Precio inicial: $9,500.00 | Final: $9,500.00
Jugo de mango 11 Oz | Precio inicial: $8,200.00 | Final: $8,200.00
Tiramisú | Precio inicial: $11,700.00 | Final: $11,700.00
Thai pollo | Precio inicial: $34,300.00 | Final: $29,155.00 (15% desc.)
Cochinita Pibil | Precio inicial: $29,600.00 | Final: $29,600.00
Amoretinto 750 ml | Precio inicial: $109,500.00 | Final: $109,500.00
Productos con descuento: 3 de 8
```
 
## Contenido del repositorio
 
- `promocion.py`: código fuente de la solución.
- `README.md`: este documento.
- `.gitignore`: archivos que Git no debe rastrear.
