"""4. Escribe un programa que al proporcionarle la siguiente clave 
HomeroSimpson1970SpringfieldUSA nos guarde el nombre, apellido, año, 
estado y país en variables independientes y posteriormente muestra 
en pantalla un mensaje de bienvenida utilizando las variables."""

print('Bienvenido al desencriptador')
clave = "HomeroSimpson1970SpringfieldUSA"

nombre = clave[0:6]
apellido = clave[6:13]
año = clave[13:17]
estado = clave[17:28]
pais = clave[28:31]
print(f'Nombre: {nombre}')
print(f'Apellido: {apellido}') 
print(f'Año de nacieminto: {año}')
print(f'Estado de nacieminto: {estado}')
print(f'Pais de nacieminto: {pais}')

