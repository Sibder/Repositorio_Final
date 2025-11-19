#  Paso a Paso para crear un repositorio con los trabajos

##  Iniciamos descargando Git desde su página oficial
1. Buscamos "Git" en el navegador
<img width="882" height="277" alt="image" src="https://github.com/user-attachments/assets/bc11a411-e0a0-4551-b3df-74889000e7ef" />
<img width="965" height="846" alt="image" src="https://github.com/user-attachments/assets/b8af4332-3eaa-45d2-81d9-beb55b4b0665" />

Lo descargamos y esperamos su instalación

## Creamos el repositorio
Una vez descargado Git y finalizada su instalación, creamos una carpeta donde vamos a subir todos los trabajos que hemos hecho,
al crear una carpeta nos colocamos sobre la barra de ubicación de la carpeta y escribimos "CMD"
esto nos abrirá directamente la consola desde el interior de esta carpeta.
<img width="624" height="368" alt="image" src="https://github.com/user-attachments/assets/38229f11-f447-47e6-b156-426a9fae22b5" />

<img width="918" height="361" alt="image" src="https://github.com/user-attachments/assets/b11147f4-d9c8-4071-ba10-69cba9e2ecbc" />


## Comprobamos si tenemos instalado Git
Antes de iniciar podemos comprobar con el comando **git --version** en la consola, si Git se instaló correctamente debería mostrar la version que estamos usando
<img width="907" height="157" alt="image" src="https://github.com/user-attachments/assets/d028a78b-4a7b-4e2a-8c57-d55125f38f01" />


## Iniciamos creando el repositorio
Una vez tenemos todo listo para iniciar, ya instalamos y verificamos Git tenemos que usar el comando **git init** dentro de la consola que abrimos en la carpeta raíz
y nos saldrá que esa misma carpeta ya creo su repositorio, después usamos el comando **git add . ** para añadir todos los elementos que están dentro de la carpeta
<img width="1245" height="271" alt="image" src="https://github.com/user-attachments/assets/cf155d51-a50e-4f6c-bdd2-76b1b9565eda" />

### Nos identificamos ante el sistema
Para añadir cambios desde neustro computador al repositorio y código tenemos que tener unas credenciales, esto nos permitirá que nos reconozcan en un repositorio grande, añadir comentarios y realizar modificaciones
- El comando para la credencial de nombre / alias es **git config --global user.name "Nombre de usuario"**
- El comando para la credencial de correo es **git config --global user.email "Nombre de correo"**
<img width="1227" height="71" alt="image" src="https://github.com/user-attachments/assets/8b520b59-8f48-4a61-bd38-47ee1127438c" />


### Subimos las carpetas
Ahora, una vez identificados por el sistema y repositorio y ya subido las carpetas al repositorio haremos el primer commit con **git commit -m "comentarios"**
<img width="1323" height="66" alt="image" src="https://github.com/user-attachments/assets/56527825-8367-4a37-abb2-36cfa82d38d3" />


Una vez subidas las carpetas tendremos que añadir un Link a Github para poder registrar estas modificaciones.
- Usaremos el comando **git remote add origin (URL)** para establecer cambios con un repositorio de Github anteriormente creado
- Después usaremos el comando **git push -u origin master** esto añade las carpetas, comentarios y cambios a un repositorio de Github anteriormente creado
<img width="1355" height="263" alt="image" src="https://github.com/user-attachments/assets/85f25a88-dee1-46d3-b90e-ab8df9f17aef" />


### Visualizar el Log
Por último y antes de finalzar todo tenemos que revisar el log para verificar que todos los cambios realizados más el comentario estén hechos correctamente
- Usamos el comando **git log** y debería salir así
<img width="833" height="136" alt="image" src="https://github.com/user-attachments/assets/b146d087-80e1-4d83-83fc-9ded7361c0cd" />
