# Prompts para trabajar con Claude

Copia el prompt, cambia lo que está entre [corchetes] y pégalo en un chat nuevo de Claude. Antes de usar la respuesta, léela: tendrás que explicarla.

## Prompt 1. Diseñar mi tema (sesión 20)

```
Soy estudiante de negocios y voy a hacer una API sobre [tu tema, por ejemplo: cafetería].
Propón dos tipos de datos relacionados: un grupo y un elemento que pertenece a ese grupo. Ejemplo: Equipo y Jugador.
Para cada uno dame de 3 a 6 campos útiles para el negocio, con su tipo (texto, número entero, precio, lista o enlace a una imagen) y un ejemplo inventado.
Usa una tabla y palabras sencillas. No escribas código.
```

## Prompt 2. Modelos y serializadores (sesión 24)

```
Escribe models.py y serializers.py para Django 5.2 y Django REST Framework. La base de datos es MongoDB con django-mongodb-backend y ya está configurada.
Mis datos son: [pega la tabla que elegiste, con los nombres de los campos sin acentos ni espacios].
Reglas:
- Solo dos modelos. El segundo lleva un ForeignKey al primero con on_delete=models.CASCADE.
- Precio: DecimalField(max_digits=8, decimal_places=2). Listas: JSONField(default=list, blank=True). Imágenes: URLField(max_length=500, blank=True).
- Cada modelo lleva __str__ que devuelva el nombre.
- En los serializadores, id = serializers.CharField(read_only=True).
- En el segundo serializador, muestra el grupo completo con read_only=True y agrega un campo [grupo]_id con PrimaryKeyRelatedField, source y write_only=True.
Dame cada archivo completo y después explica en tres renglones qué hace cada uno.
```

## Prompt 3. Vistas (sesión 25)

```
Escribe views.py para estos modelos y serializadores de Django REST Framework: [pega tu models.py y tu serializers.py].
Usa un ModelViewSet por modelo. En la vista del segundo modelo agrega una función getBy[Campo] que filtre por [campo] con __icontains, lea el valor de request.GET y responda con JsonResponse(..., safe=False).
Dame el archivo completo y explícame qué línea cambiarías para filtrar por otro campo.
```

## Prompt 4. Rutas y panel (sesión 26)

```
Escribe urls.py y admin.py para esta vista: [pega tu views.py].
En urls.py usa re_path y un routers.SimpleRouter() por vista, registrado con ''. Las rutas son ^[grupos]/ y ^[elementos]/, y la del filtro es ^[elementos]/[campo]$ con as_view({'get': 'getBy[Campo]'}).
No incluyas api/ en las rutas: ya está configurado. En admin.py registra los dos modelos.
Dame cada archivo completo.
```

## Prompt 5. Corregir un error (cualquier sesión)

```
Mi proyecto de Django REST Framework con MongoDB muestra este error: [pega los renglones del recuadro].
Este es el archivo: [pega el archivo].
Dime en una frase qué pasó, qué línea debo cambiar y cómo queda. No cambies nada más.
```

## Prompt 6. Datos para Postman (sesión 27)

```
Dame 5 ejemplos en JSON para crear registros con este serializador: [pega tu serializers.py].
Usa datos inventados y realistas en español. Deja [grupo]_id con el texto {{grupo_id}}.
```

## Antes de entregar, contesta sin ayuda

1. ¿Qué problema de negocio resuelve tu API?
2. ¿Qué campo agregaste o quitaste de lo que propuso Claude y por qué?
3. ¿Qué error te salió y cómo lo resolviste?
