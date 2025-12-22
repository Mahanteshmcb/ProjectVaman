// PROJECT VAMAN: REAL HARDWARE FIRMWARE (PHASE 1)
// This code generates the 40kHz Vortex Field to levitate the bead.

// --- PIN CONFIGURATION ---
// Connect these Arduino pins to the L298N Logic Pins (IN1, IN2, IN3, IN4)
const int PIN_0DEG   = 2;  // Group 1: Top/Bottom Emitters
const int PIN_180DEG = 3;  // Group 2: Opposite Emitters
const int PIN_90DEG  = 4;  // Group 3: Left/Right Emitters
const int PIN_270DEG = 5;  // Group 4: Opposite Emitters

void setup() {
  // Set all driver pins as outputs
  pinMode(PIN_0DEG, OUTPUT);
  pinMode(PIN_180DEG, OUTPUT);
  pinMode(PIN_90DEG, OUTPUT);
  pinMode(PIN_270DEG, OUTPUT);
  
  // Initialize Serial just for debugging (optional)
  Serial.begin(115200);
  Serial.println("Vaman Drive Active: 40kHz Vortex Mode Started.");
}

// --- THE PHYSICS ENGINE ---
// We need a 40kHz square wave (Period = 25 microseconds).
// To create a Vortex, we shift the phase of the groups by 90 degrees (6.25 microseconds).
// Sequence: 0 -> 90 -> 180 -> 270

void loop() {
  // This loop runs continuously to generate the sound waves.
  // Warning: standard delayMicroseconds() is tricky at this speed.
  // We manually tune the delays to hit exactly 40kHz.

  // --- STEP 1: Fire 0 Degrees ---
  digitalWrite(PIN_0DEG, HIGH);
  digitalWrite(PIN_180DEG, LOW);
  delayMicroseconds(6); // Wait ~1/4 wavelength
  
  // --- STEP 2: Fire 90 Degrees ---
  digitalWrite(PIN_90DEG, HIGH);
  digitalWrite(PIN_270DEG, LOW);
  delayMicroseconds(6); // Wait ~1/4 wavelength
  
  // --- STEP 3: Fire 180 Degrees ---
  digitalWrite(PIN_0DEG, LOW);
  digitalWrite(PIN_180DEG, HIGH);
  delayMicroseconds(6); // Wait ~1/4 wavelength
  
  // --- STEP 4: Fire 270 Degrees ---
  digitalWrite(PIN_90DEG, LOW);
  digitalWrite(PIN_270DEG, HIGH);
  delayMicroseconds(5); // Wait ~1/4 wavelength (tuned for loop overhead)
}