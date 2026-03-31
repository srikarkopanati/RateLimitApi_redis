from fastapi import FastAPI, HTTPException
import redis

app = FastAPI()

# Connect to Redis
r = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)

LIMIT = 5        # max requests
WINDOW = 60      # seconds


@app.get("/api")
def rate_limited_api(user_id: str):
    key = f"rate_limit:{user_id}"

    current = r.get(key)

    if current is None:
        # First request
        r.set(key, 1, ex=WINDOW)
        return {"message": "Request allowed"}

    if int(current) >= LIMIT:
        raise HTTPException(status_code=429, detail="Rate limit exceeded")

    # Increment count
    r.incr(key)
    return {"message": "Request allowed", "count": int(current) + 1}