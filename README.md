# แบบฝึกหัด: การประมวลผลพร้อมกันในโปรแกรมเครือข่าย (Concurrent Network Programming)

รายวิชา: การโปรแกรมเครือข่ายคอมพิวเตอร์
เสนอ: อาจารย์ศิวกุล คุณสุข
จัดทำโดย: อภิสิทธิ์ ก้องเวหน รหัสนักศึกษา 6714952016

---

## 📌 สรุปแบบฝึกหัด
Repository นี้จัดทำขึ้นเพื่อส่งแบบฝึกหัดเรื่อง Concurrency ในเครือข่ายคอมพิวเตอร์ ประกอบไปด้วย 2 ส่วนหลักคือ:
1. **Multithreading** - การดาวน์โหลดข้อมูลพร้อมกันด้วยการแบ่ง Thread
2. **Asynchronous Programming** - การใช้ `asyncio` และ `aiohttp` เพื่อดึงข้อมูลแบบไม่บล็อกการทำงาน (Non-blocking I/O)
3. **project** - การสร้าง `Docker` และจำลองผู้ใช้งาน `user` ที่คลิกปุ่มแบบสุ่ม
---

## 📁 โครงสร้างโปรเจกต์
- [📂 Multithreading](./Multithreading) : บรรจุไฟล์ซอร์สโค้ดและรูปภาพของแบบฝึกหัดที่ 1
- [📂 Asynchronous](./Asynchronous) : บรรจุไฟล์ซอร์สโค้ดและรูปภาพของแบบฝึกหัดที่ 2
- [📂 project](./app) : บรรจุซอร์สโค้ด Flask Server (`app.py`), `Dockerfile`, `requirements.txt`, สคริปต์จำลองผู้ใช้ (`users.py`) และรูปภาพผลลัพธ์ของแบบฝึกหัดที่ 3

---

## ⚙️ วิธีการทดสอบและรันโปรแกรม

### 1. การติดตั้งไลบรารีที่จำเป็น
```bash
# ติดตั้งสำหรับการทดสอบ Multithreading
pip install requests

# ติดตั้งสำหรับการทดสอบ Asynchronous
pip install aiohttp

### 2. การรันแบบฝึกหัดที่ 1: Multithreading
```bash
cd Multithreading
python Multithreading.py
```

### 3. การรันแบบฝึกหัดที่ 2: Asynchronous Programming
```bash
cd Asynchronous
python Asynchronous.py
```

### 4. การรันแบบฝึกหัดที่ 3: Project (Docker + Flask + User Simulation)

**ขั้นตอนที่ 1: Build Docker Image** (รันในโฟลเดอร์ที่มี `Dockerfile`)
```bash
docker build -t flask-click-app .
```

**ขั้นตอนที่ 2: รัน Flask Server ใน Container**
```bash
# เชื่อมพอร์ต 5000 และ Mount โฟลเดอร์ app เพื่อดูไฟล์ log.txt จากเครื่องหลักได้ทันที
docker run -p 5000:5000 -v "${PWD}/app:/app" --name click-server flask-click-app
```
> *หมายเหตุ: หากพอร์ต `5000` บนเครื่องถูกใช้งานอยู่ ให้เปลี่ยนเป็น `-p 5001:5000` และปรับ `BASE_URL` ในไฟล์ `users.py` ให้เป็นพอร์ต `5001` ให้ตรงกัน*

**ขั้นตอนที่ 3: รันสคริปต์จำลองผู้ใช้งานพร้อมกัน** (เปิด Terminal อีกหน้าต่าง)
```bash
python users.py
```
โปรแกรมจะจำลองผู้ใช้งาน 10 คน (10 Threads) โดยแต่ละคนจะสุ่มกดปุ่มหมายเลข 1–5 คนละ 5 ครั้ง รวมทั้งหมด 50 Requests หากทำงานสำเร็จจะแสดงสถานะ `-> 200`

**ขั้นตอนที่ 4: ตรวจสอบผลลัพธ์การบันทึก Log**
สามารถเปิดดูไฟล์ `app/log.txt` ได้โดยตรง หรือตรวจสอบภายใน Container ด้วยคำสั่ง:
```bash
docker exec click-server cat /app/log.txt
```
