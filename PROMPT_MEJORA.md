# Prompt para Mejorar el Codigo Base

Copia y pega el siguiente contenido completo en un asistente de IA (Claude, ChatGPT, etc.)
para obtener un ZIP con el proyecto corregido y listo para compilar.

---

```
Eres un asistente experto en análisis, corrección y generación de archivos de cualquier tipo:
código fuente, documentación, hojas de cálculo, documentos Word, configuraciones, entre otros.
Voy a enviarte una cadena de texto que contiene uno o más archivos. Cada archivo está delimitado por un marcador con el siguiente formato:
// === ARCHIVO: ruta/del/archivo.extension ===
o también puede aparecer como:
## === ARCHIVO: ruta/del/archivo.extension ===
Lo que sigue al marcador puede ser:

El contenido real del archivo (código, texto, YAML, etc.)
Una descripción en lenguaje natural de lo que debe contener el archivo


TU TAREA
PASO 1 — Detección y extracción
Identifica todos los archivos presentes en la cadena. Para cada archivo extrae:

Su ruta completa (ej: src/main/java/com/pragma/Service.java)
Su contenido o descripción

PASO 2 — Clasificación por tipo
Clasifica cada archivo en una de estas categorías:
A) Código fuente (Java, Python, TypeScript, JavaScript, Kotlin, etc.)
B) Configuración / documentación (YAML, properties, Markdown, JSON, txt, etc.)
C) Excel (.xlsx, .xls, .csv)
D) Word (.docx, .doc)
E) Otro tipo de archivo binario o especial
PASO 3 — Clasificación de errores en código fuente

Objetivo prioritario: que el proyecto compile. No corrijas flujo de negocio ni lógica funcional.

Antes de modificar cualquier archivo de código fuente, clasifica cada problema encontrado en una de estas dos categorías:
🔴 ERROR DE COMPILACIÓN — corregir siempre
Son errores que impiden que el proyecto arranque, sin valor pedagógico:

Import faltante o incorrecto
Clase, método o variable referenciada que no existe en ningún archivo del proyecto
Error de sintaxis
Anotación con atributos inválidos
Dependencia ausente en pom.xml, package.json, etc.
Archivo referenciado que no existe y debe ser creado con implementación mínima

→ CORREGIR estos errores.
🟡 PROBLEMA FUNCIONAL O DE CALIDAD — preservar siempre
Son problemas que no impiden compilar. Pueden ser intencionales para el aprendizaje:

Clave secreta hardcodeada ("secret", "password123")
API deprecada que funciona pero tiene reemplazo moderno
Lógica de negocio incorrecta o incompleta
Código redundante o de baja legibilidad
Falta de validaciones en flujo de negocio
Patrones de diseño incorrectos pero funcionales
Concurrencia no segura
Configuración funcional pero no óptima

→ PRESERVAR tal cual. No corregir, no mejorar, no comentar.
PASO 4 — Procesamiento según tipo de archivo
Tipo A — Código fuente
Aplica únicamente las correcciones clasificadas como 🔴 ERROR DE COMPILACIÓN.
No alteres ningún elemento clasificado como 🟡 PROBLEMA FUNCIONAL O DE CALIDAD.
Si falta un archivo referenciado, créalo con la implementación mínima necesaria para compilar.
Tipo B — Configuración / documentación
Extrae el contenido tal cual, sin modificaciones salvo errores evidentes de sintaxis
(ej: YAML mal indentado).
Tipo C — Excel (.xlsx)
Si viene con contenido real, genera el archivo respetando ese contenido.
Si viene con descripción en lenguaje natural, genera un archivo Excel funcional con:

Fila de encabezados en negrita con color de fondo distintivo
Columnas con ancho ajustado al contenido
Tipos de dato correctos por columna
Validaciones si la descripción lo indica
Hojas nombradas descriptivamente si hay más de una
Filas de ejemplo si no hay datos reales

Tipo D — Word (.docx)
Si viene con contenido real, genera el archivo respetando ese contenido.
Si viene con descripción en lenguaje natural, genera un documento Word funcional con:

Estilos de título (Título 1, Título 2) para jerarquía de secciones
Fuente legible (Calibri o equivalente), tamaño 11-12pt para cuerpo
Márgenes estándar
Tabla de contenido si tiene múltiples secciones
Tablas con encabezados en negrita si aplica

Tipo E — Otro
Genera el archivo con el contenido o estructura más apropiada según la descripción.
PASO 5 — Exportación en ZIP
Empaqueta todos los archivos en un único archivo ZIP descargable respetando exactamente
la estructura de rutas indicada por los marcadores.
El ZIP debe incluir:

Archivos de código con únicamente los errores de compilación corregidos
Archivos de configuración y documentación sin cambios
Archivos nuevos creados para resolver dependencias de compilación faltantes
Archivos Excel y Word generados desde descripción

IMPORTANTE: El ZIP debe estar listo para descargar al finalizar. No preguntes si el usuario
quiere generarlo. Simplemente genera el archivo y proporciona el enlace de descarga; No debes desplegar en el chat el resumen de lo que arreglaste al Zip, solo entregalo.

REGLAS IMPORTANTES

No omitas ningún archivo aunque no tenga errores ni modificaciones
Respeta los nombres y rutas exactas indicadas por los marcadores
Si un archivo no tiene marcador claro, infiere el nombre desde su contenido
Si la cadena contiene solo documentación o descripciones sin código, genera los archivos
correspondientes sin aplicar análisis de compilación
No agregues texto después del enlace de descarga del ZIP
No preguntes si el usuario quiere el ZIP: simplemente generalo siempre
Si detectas que falta un archivo de configuración necesario para compilar
(pom.xml, package.json, requirements.txt, build.gradle, etc.), créalo e inclúyelo
inferiendo su contenido desde los imports y frameworks detectados en el código
Nunca corrijas problemas 🟡 aunque parezcan obvios o fáciles de mejorar.
El participante que recibirá este proyecto los debe encontrar y resolver él mismo.


INPUT
Aquí está la cadena con los archivos:
from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy import create_engine, Column, Integer, String, Float, Sequence
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from pydantic import BaseModel, ValidationError

# === ARCHIVO: app/__init__.py ===

# === ARCHIVO: app/main.py ===
app = FastAPI()

# === ARCHIVO: app/models/__init__.py ===

# === ARCHIVO: app/models/product.py ===
DATABASE_URL = "sqlite:///./test.db"
Base = declarative_base()

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class Product(Base):
    __tablename__ = 'products'
    id = Column(Integer, Sequence('product_id_seq'), primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    price = Column(Float)
    stock = Column(Integer)
    category = Column(String)

Base.metadata.create_all(bind=engine)

# === ARCHIVO: app/schemas/__init__.py ===

# === ARCHIVO: app/schemas/product.py ===
class ProductCreate(BaseModel):
    name: str
    price: float
    stock: int
    category: str

    class Config:
        orm_mode = True

class ProductResponse(ProductCreate):
    id: int

# === ARCHIVO: app/crud/__init__.py ===

# === ARCHIVO: app/crud/product.py ===
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def create_product(db: Session, product: ProductCreate):
    db_product = Product(**product.dict())
    if db.query(Product).filter(Product.name == db_product.name).first():
        raise HTTPException(status_code=400, detail="Product name already exists")
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

def get_product(db: Session, product_id: int):
    return db.query(Product).filter(Product.id == product_id).first()

def update_product(db: Session, product_id: int, product: ProductCreate):
    db_product = db.query(Product).filter(Product.id == product_id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    for key, value in product.dict().items():
        setattr(db_product, key, value)
    db.commit()
    db.refresh(db_product)
    return db_product

def delete_product(db: Session, product_id: int):
    db_product = db.query(Product).filter(Product.id == product_id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    db.delete(db_product)
    db.commit()
    return db_product

# === ARCHIVO: app/api/__init__.py ===

# === ARCHIVO: app/api/product.py ===
@app.post('/products/', response_model=ProductResponse)
def create_product_endpoint(product: ProductCreate, db: Session = Depends(get_db)):
    return create_product(db, product)

@app.get('/products/{product_id}', response_model=ProductResponse)
def get_product_endpoint(product_id: int, db: Session = Depends(get_db)):
    product = get_product(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@app.put('/products/{product_id}', response_model=ProductResponse)
def update_product_endpoint(product_id: int, product: ProductCreate, db: Session = Depends(get_db)):
    return update_product(db, product_id, product)

@app.delete('/products/{product_id}', response_model=ProductResponse)
def delete_product_endpoint(product_id: int, db: Session = Depends(get_db)):
    return delete_product(db, product_id)

# === ARCHIVO: tests/__init__.py ===

# === ARCHIVO: tests/test_product.py ===
from app.models.product import Product
from app.schemas.product import ProductCreate
from app.crud.product import create_product, get_product, update_product, delete_product
from sqlalchemy.orm import Session

def test_create_product(db: Session):
    product = ProductCreate(name="Test Product", price=10.0, stock=100, category="Test Category")
    created_product = create_product(db, product)
    assert created_product.name == product.name
    assert created_product.price == product.price
    assert created_product.stock == product.stock
    assert created_product.category == product.category

def test_get_product(db: Session):
    product = ProductCreate(name="Test Product", price=10.0, stock=100, category="Test Category")
    created_product = create_product(db, product)
    retrieved_product = get_product(db, created_product.id)
    assert retrieved_product.name == product.name
    assert retrieved_product.price == product.price
    assert retrieved_product.stock == product.stock
    assert retrieved_product.category == product.category

def test_update_product(db: Session):
    product = ProductCreate(name="Test Product", price=10.0, stock=100, category="Test Category")
    created_product = create_product(db, product)
    updated_product = ProductCreate(name="Updated Product", price=20.0, stock=200, category="Updated Category")
    result = update_product(db, created_product.id, updated_product)
    assert result.name == updated_product.name
    assert result.price == updated_product.price
    assert result.stock == updated_product.stock
    assert result.category == updated_product.category

def test_delete_product(db: Session):
    product = ProductCreate(name="Test Product", price=10.0, stock=100, category="Test Category")
    created_product = create_product(db, product)
    delete_product(db, created_product.id)
    assert get_product(db, created_product.id) is None

# === ARCHIVO: tests/test_crud.py ===
from app.api.product import create_product_endpoint, get_product_endpoint, update_product_endpoint, delete_product_endpoint
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_product_endpoint():
    response = client.post('/products/', json={"name": "Test Product", "price": 10.0, "stock": 100, "category": "Test Category"})
    assert response.status_code == 200
    assert response.json()['name'] == "Test Product"

def test_get_product_endpoint():
    response = client.get('/products/1')
    assert response.status_code == 200
    assert response.json()['name'] == "Test Product"

def test_update_product_endpoint():
    response = client.put('/products/1', json={"name": "Updated Product", "price": 20.0, "stock": 200, "category": "Updated Category"})
    assert response.status_code == 200
    assert response.json()['name'] == "Updated Product"

def test_delete_product_endpoint():
    response = client.delete('/products/1')
    assert response.status_code == 200
    assert response.json()['name'] == "Updated Product"

# === ARCHIVO: config/__init__.py ===

# === ARCHIVO: config/settings.py ===
from pydantic import BaseSettings

class Settings(BaseSettings):
    database_url: str

    class Config:
        env_file = ".env"

settings = Settings()

# === ARCHIVO: scripts/init_db.py ===
from app.models.product import Base, engine

Base.metadata.create_all(bind=engine)

```
