# Documento 2. Modelado UML — rescEU-Kit

Los diagramas UML reflejan con fidelidad la arquitectura real implementada en Django (`app/models/`, `app/services/` y `app/views/`). Sus fuentes editables en PlantUML se encuentran en [docs/uml/](./uml/).

---

## 1. Diagrama de Casos de Uso

Fuente PlantUML: [01_casos_de_uso.puml](./uml/01_casos_de_uso.puml)

```mermaid
flowchart LR
    Ciudadano(["Ciudadano / Visitante"])
    Usuario(["Usuario Registrado"])
    Admin(["Administrador (Staff)"])

    Usuario -.->|generaliza| Ciudadano

    subgraph Sistema ["Plataforma Web rescEU-Kit"]
        CU01(["CU-01: Calcular necesidades 72h"])
        CU02(["CU-02: Explorar catálogo y comparar kits"])
        CU03(["CU-03: Carrito y checkout simulado"])
        CU03a(["CU-03a: Validar stock y bloqueo"])
        CU04(["CU-04: Descargar Ficha PDF"])
        CU05(["CU-05: Consultar perfil e historial"])
        CU06(["CU-06: Reservar stock Protección Civil"])
        CU07(["CU-07: Activar/Desactivar Alerta Roja"])
        CU08(["CU-08: Registrar auditoría de inventario"])
    end

    Ciudadano --> CU01
    Ciudadano --> CU02
    Ciudadano --> CU03
    Ciudadano --> CU04
    Usuario --> CU05
    Admin --> CU06
    Admin --> CU07

    CU03 -.->|"<<include>>"| CU03a
    CU04 -.->|"<<extend>> tras pedido confirmado"| CU03
    CU06 -.->|"<<include>>"| CU08
    CU07 -.->|"<<include>>"| CU08
```

---

## 2. Diagrama de Clases del Dominio

Fuente PlantUML: [02_clases_dominio.puml](./uml/02_clases_dominio.puml)

Coherente 1:1 con los modelos de Django en `app/models/catalogo.py`, `app/models/pedidos.py` y `app/models/alertas.py`.

```mermaid
classDiagram
    class CategoriaKit {
        <<enumeration>>
        FAMILIAR
        TRAUMA
        BLACKOUT
        GOBAG
    }

    class EstadoPedido {
        <<enumeration>>
        CONFIRMADO
        CANCELADO
    }

    class NivelEstadoAlerta {
        <<enumeration>>
        NORMAL
        PRECAUCION
        ALERTA_ROJA
    }

    class User {
        +id: int
        +username: str
        +email: str
        +is_staff: bool
    }

    class Kit {
        +id: int
        +sku: str
        +nombre: str
        +categoria: CategoriaKit
        +precio: Decimal
        +stock_total: int
        +stock_reservado: int
        +umbral_stock_bajo: int
        +bloqueado_alerta: bool
        +stock_disponible() int
        +tiene_stock_bajo() bool
        +estado_disponibilidad() str
    }

    class CalculoResiliencia {
        +id: int
        +adultos: int
        +ninos: int
        +mayores: int
        +total_personas: int
        +litros_agua_72h: int
        +calorias_kcal_72h: int
        +creado_en: datetime
    }

    class Pedido {
        +id: int
        +codigo_pedido: str
        +estado: EstadoPedido
        +total: Decimal
        +adultos: int
        +ninos: int
        +mayores: int
        +agua_72h_litros: int
        +calorias_72h_kcal: int
        +checklist_json: list
        +nombre_contacto_cifrado: str
        +telefono_cifrado: str
        +direccion_cifrada: str
        +codigo_postal: str
        +total_personas() int
    }

    class LineaPedido {
        +id: int
        +cantidad: int
        +precio_unitario: Decimal
        +subtotal: Decimal
    }

    class EstadoAlerta {
        +id: int
        +activa: bool
        +nivel: NivelEstadoAlerta
        +motivo: str
        +actualizado_en: datetime
    }

    class RegistroInventario {
        +id: int
        +accion: str
        +detalle: str
        +creado_en: datetime
    }

    User "0..1" --> "0..*" CalculoResiliencia : guarda
    User "0..1" --> "0..*" Pedido : realiza
    User "0..1" --> "0..*" EstadoAlerta : actualiza
    User "0..1" --> "0..*" RegistroInventario : ejecuta
    Pedido "1" *-- "1..*" LineaPedido : contiene
    LineaPedido "0..*" --> "1" Kit : referencia
    Kit "1" --> "0..*" RegistroInventario : audita
    Kit --> CategoriaKit
    Pedido --> EstadoPedido
    EstadoAlerta --> NivelEstadoAlerta
```

---

## 3. Diagrama de Secuencia del Proceso de Compra Simulada

Fuente PlantUML: [03_secuencia_checkout.puml](./uml/03_secuencia_checkout.puml)

```mermaid
sequenceDiagram
    autonumber
    actor Ciudadano
    participant V as checkout_view
    participant PS as pedido_service
    participant SS as seguridad_service (Fernet)
    participant DB as SQLite / PostgreSQL
    participant PDF as pdf_service (ReportLab)

    Ciudadano->>V: POST /checkout/ (datos simulados)
    V->>PS: confirmar_pedido_simulado(items, contacto, calculo)
    PS->>DB: BEGIN TRANSACTION + select_for_update() sobre Kit
    DB-->>PS: filas bloqueadas

    alt Kit bloqueado por Alerta Roja
        PS-->>V: AlertaRojaActivaError
        V-->>Ciudadano: Mensaje de bloqueo + redirección a carrito
    else Stock disponible < cantidad solicitada
        PS-->>V: StockInsuficienteError (ROLLBACK)
        V-->>Ciudadano: Mensaje indicando stock disponible
    else Stock válido
        PS->>SS: cifrar_dato(nombre, telefono, direccion)
        SS-->>PS: tokens cifrados Fernet
        PS->>DB: Crear Pedido + LineaPedido + descontar stock_total (COMMIT)
        DB-->>PS: Pedido guardado
        PS-->>V: Pedido (RESCEU-...)
        V-->>Ciudadano: Redirección a pedido_confirmado_view
        Ciudadano->>V: GET /pedido/codigo/pdf/
        V->>PDF: generar_ficha_resiliencia_pdf(pedido)
        PDF-->>V: bytes PDF
        V-->>Ciudadano: Descarga Ficha de Resiliencia PDF
    end
```
