from fastapi import FastAPI,HTTPException
from pydantic import BaseModel

app = FastAPI()
products_db = [
    {"id": 101, "name": "Bàn phím cơ", "stock": 5, "price": 1200000.0},
    {"id": 102, "name": "Chuột Gaming", "stock": 2, "price": 600000.0}
]
orders_db = []

class ProductSchema(BaseModel):
    product_id : int
    quantity : int

@app.post('/product/{order_id}')
def post_student( product:ProductSchema):
    for i in range(0,len(products_db)):
        if product.product_id == products_db[i]['id']:
            if product.quantity <= 0:
                raise HTTPException(
                    status_code=400,
                    detail='Số lượng mua phải lớn hơn 0'
                )
            elif product.quantity > products_db[i]['stock']:
                raise HTTPException(
                    status_code=400,
                    detail='Không đủ hàng'
                )
            else:
                products_db[i]['stock']=products_db[i]['stock']-product.quantity
                new_order={
                    'id':product.product_id,
                    'quantity':product.quantity
                }
                orders_db.append(new_order)
            
            return{
                'message':'Thêm thành công',
                'data': orders_db,
            }