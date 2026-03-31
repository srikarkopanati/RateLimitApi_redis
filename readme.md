# 🚀 Redis Rate Limiter (FastAPI)

## 📌 Project Overview

This project implements a **Rate Limiter API** using **FastAPI** and **Redis**.

A rate limiter restricts how many requests a user can make within a specific time window.

Example:

> A user can only make **5 requests per 60 seconds**

---

## 🧠 Why Rate Limiting?

Without rate limiting:

* Users can spam APIs
* Servers can crash (DoS-like behavior)
* Increased infrastructure cost

Rate limiting ensures:

* Fair usage
* System stability
* Security

---

## 🏗️ Architecture

```
Client → FastAPI → Redis → Decision → Response
```

---

## ⚙️ Tech Stack

* Python
* FastAPI
* Redis (in-memory data store)

---

## 🚀 Setup Instructions

### 1. Install dependencies

```bash
pip install fastapi uvicorn redis
```

---

### 2. Run Redis (Docker)

```bash
docker run -d -p 6379:6379 redis
```

---

### 3. Run FastAPI Server

```bash
uvicorn main:app --reload
```

---

## 📂 Code Explanation

### 🔌 Redis Connection

```python
r = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)
```

---

### ⚙️ Configuration

```python
LIMIT = 5
WINDOW = 60
```

---

### 🔑 Key Design

```
rate_limit:{user_id}
```

Example:

```
rate_limit:srikar → 3
```

---

### 🧠 Core Logic

#### First Request

```python
if current is None:
    r.set(key, 1, ex=WINDOW)
```

Creates key with expiry (TTL)

---

#### Increment Requests

```python
r.incr(key)
```

---

#### Limit Exceeded

```python
raise HTTPException(status_code=429)
```

---

## ⏳ TTL (Time-To-Live)

```python
r.set(key, 1, ex=WINDOW)
```

* Automatically deletes key after 60 seconds
* No manual reset required

---

## 🔥 Why Redis?

### Advantages:

1. ⚡ Extremely fast (in-memory)
2. ⏳ Built-in expiry (TTL)
3. 🔢 Atomic operations (INCR)
4. 📈 Highly scalable

---

## 🧪 How to Test

### Step 1: Call API

```
http://127.0.0.1:8000/api?user_id=srikar
```

---

### Step 2: Expected Behavior

| Request | Output    |
| ------- | --------- |
| 1–5     | Allowed   |
| 6       | 429 Error |

---

### Step 3: Wait 60 seconds

* Requests reset automatically

---

## 🔍 Inspect Redis (IMPORTANT)

### Open CLI

```bash
redis-cli
```

---

### View Keys

```bash
KEYS *
```

---

### Get Value

```bash
GET rate_limit:srikar
```

---

### Check TTL

```bash
TTL rate_limit:srikar
```

---

### Real-Time Monitoring

```bash
MONITOR
```

You will see:

```
SET rate_limit:srikar 1 EX 60
INCR rate_limit:srikar
```

---

## ⚠️ Notes

* `KEYS *` should not be used in production
* Use `SCAN` instead

---

## 🧠 Key Learning

Redis acts as:

> A super-fast counter with auto-expiry

---

## ⚠️ Limitation

This implementation uses a **Fixed Window Rate Limiter**.

Problem:

* Burst requests at window boundaries

---

## 🚀 Future Improvements

* Sliding Window Rate Limiter
* Token Bucket Algorithm
* Middleware-based implementation
* Distributed rate limiting

---

## 🧾 Summary

* Built a rate limiter using Redis
* Used TTL for automatic reset
* Used INCR for atomic counting
* Achieved fast and scalable request control

---

## 📌 Final Thought

Redis is ideal for rate limiting because it provides:

* Fast access
* Temporary storage
* Atomic operations

Making it perfect for real-time systems.
