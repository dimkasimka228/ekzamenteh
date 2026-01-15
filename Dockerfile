# образ
FROM python:3.13-alpine

# директорія
WORKDIR /app

# залежн
COPY requirements.txt .

# встан. залежн
RUN pip install --no-cache-dir -r requirements.txt


COPY . .

 
CMD ["python", "main.py"]
