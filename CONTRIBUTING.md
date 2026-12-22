# Contribuir a GTBA

## Principios de trabajo

- Verificar el estado real del repositorio antes de modificarlo.
- Trabajar en ramas descriptivas; no desarrollar directamente sobre `main`.
- Mantener cambios pequeños, revisables y con evidencia.
- No declarar una función terminada sin prueba reproducible.
- No incorporar recursos sin conocer su procedencia, licencia y restricciones.
- No incluir secretos, claves API, credenciales ni datos personales.

## Ramas y Pull Requests

- `main`: línea estable.
- `feat/<tema>`: funcionalidades.
- `fix/<tema>`: correcciones.
- `docs/<tema>`: documentación.
- `research/<tema>`: investigación y datos de referencia.

Abrir Pull Request hacia `main`, describiendo objetivo, alcance, archivos afectados, pruebas ejecutadas, limitaciones y riesgos. No fusionar cambios con validaciones rojas o sin revisar.

## Archivos grandes

Instalar Git LFS y verificar que esté activo antes de agregar archivos cubiertos por `.gitattributes`. No versionar carpetas generadas por Unreal, cachés, renders temporales ni builds locales.

## Evidencia y estado

Usar estos estados en Issues y PR:

- **VERDE:** comprobado con evidencia.
- **ROJO:** prueba fallida o bloqueo confirmado.
- **PENDIENTE:** aún no verificado.
- **BLOQUEADO:** depende de una decisión, acceso o recurso externo.

Distinguir siempre entre implementado, probado y planificado.
