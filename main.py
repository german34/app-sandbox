from fastapi import FastAPI, HTTPException

app = FastAPI()
# Global

items = []
@app.get("/")
def root():

	return {"Hello" : "World"}


@app.post("/items")
def create_item(item: str):
	items.append(item)
	return items
# curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:8000/items?item=orange'

@app.get("/items")
def list_items(limit: int = 10):
	return items[0:limit]
# curl -X GET 'http://127.0.0.1:8000/items?limit=3'

@app.get("/items/{item_id}")
def get_item(item_id: int) -> str:
	if item_id < len(items):
		item = items[item_id]
		return item
	else: raise HTTPException(status_code=404, detail="Item Not Found.")

# curl -X GET http://127.0.0.1:8000/items/1
