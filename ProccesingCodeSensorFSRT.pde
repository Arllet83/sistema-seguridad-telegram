
// Código para Processing - Interfaz visual con alerta
// Recibe datos del Arduino, muestra barra y guarda archivo para Telegram

import processing.serial.*;

Serial myPort;        // Puerto serial
String val;           // Datos que llegan
int sensorValue = 0;  // Valor del sensor
boolean alertaEnviada = false;  // Para no enviar alertas repetidas

void setup() {
  size(500, 350);  // Ventana más grandeeditable
  
  printArray(Serial.list());  // Muestra puertos disponibles en consola
  myPort = new Serial(this, "COM8", 9600);
  myPort.bufferUntil('\n');
  
  println(" Sistema iniciado. Carpeta de trabajo: " + sketchPath());
}

void draw() {
  background(30, 30, 40);  // Fondo gris oscuro
  
  // === TÍTULO ===
  fill(200, 200, 255);
  textSize(18);
  text("SISTEMA DE SEGURIDAD - SENSOR DE PRESION", 50, 30);
  
  // === VALOR NUMÉRICO ===
  fill(255);
  textSize(28);
  text("Presion: " + sensorValue, 50, 90);
  
  // === BARRA DE PRESIÓN ===
  fill(60, 60, 70);
  rect(50, 130, 400, 40, 5);
  
  float barWidth = map(sensorValue, 0, 1023, 0, 400);
  if (sensorValue > 500) {
    fill(245, 69, 69);  // Rojo si es alta
  } else {
    fill(127, 214, 81);  // Verde si es baja
  }
  rect(50, 130, barWidth, 40, 5);
  
  // === ESTADO ===
  if (sensorValue > 500) {
    // ALERTA
    fill(237, 43, 43);
    textSize(32);
    text(" ALERTA! PRESION DETECTADA ", 70, 230);
    
    // Guarda archivo para que Python envíe la alerta (solo una vez)
    if (!alertaEnviada) {
      String[] alerta = {"ALERTA"};
      String rutaArchivo = "C:/Users/HP/Documents/XD/Security Project/alerta.txt";
      saveStrings(rutaArchivo, alerta);
      alertaEnviada = true;
      println(" Alerta guardada en: " + rutaArchivo);
      
      // Verifica que el archivo se creó
      File f = new File(rutaArchivo);
      if (f.exists()) {
        println(" Archivo creado correctamente");
      } else {
        println(" ERROR: No se pudo crear el archivo");
      }
    }
  } else {
    // SIN ALERTA
    fill(127, 214, 81);
    textSize(20);
    text(" Sistema vigilando...", 140, 230);
    alertaEnviada = false;  // Resetea para la próxima alerta
  }
  
  // === INFORMACIÓN DE RED ===
  fill(150, 150, 180);
  textSize(12);
  text("IP del Arduino: 192.168.15.41 (conectado por Ethernet)", 50, 300);
  text("Sensor FSR en pin A0 | Presion: " + sensorValue, 50, 320);
}

// Función que se activa cuando llegan datos por el puerto serial
void serialEvent(Serial myPort) {
  val = myPort.readStringUntil('\n');
  if (val != null) {
    val = trim(val);
    String[] parts = split(val, ',');
    
    if (parts.length == 2) {
      if (parts[0].equals("presion")) {
        sensorValue = int(parts[1]);
      }
    }
  }
}
