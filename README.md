# Descripción
Este programa simula un proceso de "desencriptación" mediante la manipulación de cadenas de texto (strings). El objetivo es procesar una clave alfanumérica fija para extraer y segmentar información específica (nombre, apellido, año y ubicación) almacenándola en variables independientes.

## Conceptos Aplicados
* **String Slicing**: Uso técnico de rangos de índices [inicio:fin] para recortar fragmentos específicos de una cadena.
* **Manejo de Índices**: Comprensión de la posición de los caracteres (comenzando desde el índice 0).
* **Salida Estructurada**: Presentación de datos mediante f-strings, permitiendo una visualización limpia y organizada de la información extraída.

## Segmentación de la Clave
* **La clave procesada es**: HomeroSimpson1970SpringfieldUSA

El programa utiliza los siguientes rangos para la extracción:

Nombre: Caracteres del 0 al 6.

Apellido: Caracteres del 6 al 13.

Año: Caracteres del 13 al 17.

Estado: Caracteres del 17 al 28.

País: Caracteres del 28 al 31.
