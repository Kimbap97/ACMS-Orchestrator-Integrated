// sniffer/main.cpp
#include <iostream>
#include <string>
#include <curl/curl.h> // Para reportar al backend

void report_anomaly(std::string detail) {
    CURL *curl;
    curl = curl_easy_init();
    if(curl) {
        std::string url = "http://backend:8000/api/report/";
        std::string post_fields = "detail=" + detail + "&severity=HIGH";
        curl_easy_setopt(curl, CURLOPT_URL, url.c_str());
        curl_easy_setopt(curl, CURLOPT_POSTFIELDS, post_fields.c_str());
        curl_easy_perform(curl);
        curl_easy_cleanup(curl);
    }
}

int main() {
    std::cout << "[*] Iniciando sniffer de red en C++..." << std::endl;
    // Simulación de detección de ataque (Buffer Overflow o Port Scan) 
    while(true) {
        // Lógica de monitoreo...
        std::cout << "[!] Actividad sospechosa detectada." << std::endl;
        report_anomaly("Posible escaneo de puertos detectado por agente C++");
        break; 
    }
    return 0;
}