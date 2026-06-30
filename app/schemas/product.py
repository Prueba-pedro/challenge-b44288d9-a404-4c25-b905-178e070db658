class ProductCreate(BaseModel):
    name: str
    price: float
    stock: int
    category: str

    class Config:
        orm_mode = True

class ProductResponse(ProductCreate):
    id: int