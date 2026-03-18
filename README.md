# Gestor de Archivos S3

Luis Alberto González Escamilla

## Descripción del proyecto

**Nombre de la aplicación:** Gestor de Archivos S3

**Problema que busca resolver:** Gestionar archivos de forma remota sin depender de un disco local. Muchas aplicaciones necesitan almacenar archivos que sean accesibles desde cualquier lugar, pero guardarlos directamente en un servidor tiene limitaciones: el espacio es finito, no hay redundancia y se pierden si el servidor falla. Esta aplicación resuelve ese problema utilizando Amazon S3 como almacenamiento externo, permitiendo subir, listar, descargar y eliminar archivos desde un navegador web, sin instalar nada en la máquina del usuario.

## Diagrama de arquitectura

<img width="1037" height="743" alt="screenshot-2026-03-17_18-29-05" src="https://github.com/user-attachments/assets/60d851e1-cfad-4ebd-9fed-45558ab95e01" />

## Descripción del diagrama

La arquitectura se compone de dos servicios de AWS: una instancia EC2 que ejecuta la aplicación y un bucket S3 que almacena los archivos.

La instancia EC2 (t3.micro, Ubuntu 22.04) corre una aplicación Flask en Python directamente en el puerto 80\. Esta aplicación sirve una página HTML al navegador del usuario y expone cuatro rutas que corresponden a las cuatro operaciones CRUD sobre S3: subir (put\_object), listar (list\_objects), descargar (get\_object) y eliminar (delete\_object). La comunicación con S3 se realiza mediante boto3, el SDK de AWS para Python.

La autenticación entre EC2 y S3 se maneja mediante un IAM Role asignado a la instancia. Esto permite que boto3 obtenga credenciales temporales automáticamente.

El acceso a la instancia está controlado por un Security Group, permitiendo únicamente tráfico SSH (puerto 22\) para administración y HTTP (puerto 80\) para que los usuarios accedan a la aplicación. Los archivos solo son accesibles a través de la aplicación.

El flujo es directo: el usuario interactúa con Flask a través del navegador, Flask procesa la solicitud y se comunica con S3 usando boto3, y el resultado se devuelve al usuario como HTML renderizado o como descarga de archivo.

Link al repositorio

[https://github.com/LinguiniPanini/simple-file-manager/tree/main](https://github.com/LinguiniPanini/simple-file-manager/tree/main)

Link al video

[https://youtu.be/qEbDAG1cqj4](https://youtu.be/qEbDAG1cqj4)
