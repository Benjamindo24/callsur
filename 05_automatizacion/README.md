# Reparto automático de postulaciones

Recibe las postulaciones, las reparte entre dos analistas de selección y les recuerda cada mañana a quién falta llamar. Hecho en Power Automate, con Microsoft Forms, Excel en línea y Outlook.

![Correo que recibe cada analista a las 8:30](imagenes/correo_diario.png)

*Correo que recibe cada analista de lunes a viernes a las 8:30. Las personas son ficticias.*

## El problema
Cada analista publica su propio aviso. Si una persona postula a los dos, ambas pueden llamarla sin saberlo. Y como nadie registra a quién falta llamar, a otros postulantes pueden no llamarlos nunca.

## La solución
El flujo asigna cada postulación a una sola analista según el último dígito del RUT (el que va antes del guion), y cada mañana le recuerda a quién le falta llamar.

```mermaid
flowchart LR
    A[Formulario] --> B[Corrige el<br/>formato del RUT]
    B --> C{¿Último dígito<br/>par?}
    C -->|Sí| D[Planilla<br/>de Daniela]
    C -->|No| E[Planilla<br/>de Javiera]
    D --> F[Correo diario con<br/>los pendientes]
    E --> F
    C -.->|Si algo falla| G[Correo de aviso]
```

Así se ve el reparto dentro de Power Automate:

![Reparto en Power Automate: par a Daniela, impar a Javiera](imagenes/reparto.png)

## Qué probé
Envié seis postulaciones ficticias, con el RUT escrito de distintas formas. Tres me hicieron cambiar algo:

| Caso | Qué pasó | Qué cambié |
|---|---|---|
| RUT sin guion | Llegó a la analista equivocada | El flujo agrega el guion |
| Texto en vez del RUT | La postulación se perdió sin aviso | Se envía un correo de aviso a una analista |
| Misma persona dos veces | Quedaron dos filas | Se marcan como repetidas y la analista decide |

**Correo programado.** Al ejecutarlo a mano funcionaba, pero la primera mañana no llegó: la hora de inicio estaba en hora universal y no en hora de Chile. Lo corregí y comprobé que saliera solo.

**RUT sin guion, antes del cambio.** El flujo leyó el dígito verificador como si fuera el último dígito y mandó a Paula a la otra analista:

![Planilla con un RUT sin guion](imagenes/rut_sin_guion.png)

**Postulaciones repetidas.** Quedan en rojo en la planilla:

![Planilla con los RUT repetidos en rojo](imagenes/planilla_repetidos.png)

## Qué no automaticé
Automaticé lo repetitivo y confiable. Lo que hay que verificar queda en las analistas:

- **Revisar el CV:** el formulario no lo recibe. Puntuarlo y decidir a quién llamar primero queda en las analistas.
- **Cuarto medio:** se confirma en la llamada. Aunque la persona lo marque en el formulario, igual habría que revisarlo.
- **Validar el RUT:** el flujo corrige el formato, pero no comprueba que esté completo. La analista lo confirma en la llamada.
- **Postulaciones repetidas:** el flujo las marca, pero no las borra. La analista decide.
