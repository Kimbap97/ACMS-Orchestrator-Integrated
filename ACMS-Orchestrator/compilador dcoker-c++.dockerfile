# Usamos una imagen base de C++
FROM gcc:latest

# Instalamos libcurl (esencial para que el código del proyecto #14 compile)
RUN apt-get update && apt-get install -y \
    libcurl4-openssl-dev \
    && rm -rf /var/lib/apt/lists/*

# Copiamos el código
WORKDIR /app
COPY . .

# Compilamos vinculando la librería curl (-lcurl)
RUN g++ -o sniffer main.cpp -lcurl

# Ejecutamos
CMD ["./sniffer"]