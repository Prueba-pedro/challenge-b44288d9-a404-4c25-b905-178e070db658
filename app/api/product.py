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