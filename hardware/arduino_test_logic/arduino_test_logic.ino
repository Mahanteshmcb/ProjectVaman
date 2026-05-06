// VAMAN PROJECT: LOGIC VALIDATOR
// We simulate the 74 emitters using math.
// We print the "Firing Order" to the Serial Monitor.

struct Emitter {
  float x;
  float y;
  int pin; // Simulated Pin
  int phase_us;
};

// We will simulate just 5 test emitters from your ring
// (In the full version, this list has 74 entries)
Emitter test_ring[] = {
  {3.5, 2.1, 2, 0},   // Example coordinates
  {1.0, 4.0, 3, 0},
  {-2.5, 3.0, 4, 0},
  {-3.0, -1.5, 5, 0},
  {1.5, -3.5, 6, 0}
};

const int NUM_TEST = 5;
const float SPEED_SOUND = 0.0343; // cm/us
const int PERIOD = 25; // 40kHz = 25us period

void setup() {
  Serial.begin(115200);
  Serial.println("--- PROJECT VAMAN HARDWARE LOGIC TEST ---");
  Serial.println("Calculating Phase Delays for constructive interference...");
  
  // 1. Calculate and Print Phase Delays
  for(int i=0; i<NUM_TEST; i++) {
    float dist = sqrt(sq(test_ring[i].x) + sq(test_ring[i].y));
    
    // Time for sound to reach center
    float travel_time = dist / SPEED_SOUND; 
    
    // The Phase Delay needed
    // We want the wave to arrive at T=0 (mod 25)
    // So we delay by: Period - (TravelTime % Period)
    int remainder = (int)travel_time % PERIOD;
    int delay_us = PERIOD - remainder;
    
    test_ring[i].phase_us = delay_us;
    
    Serial.print("Emitter "); Serial.print(i);
    Serial.print(" | Dist: "); Serial.print(dist);
    Serial.print("cm | Phase Delay: "); Serial.print(delay_us);
    Serial.println(" us");
  }
  
  Serial.println("\n--- SIMULATING FIRING SEQUENCE (1 Cycle) ---");
}

void loop() {
  // Simulate the firing loop that would happen in the real device
  // We print "FIRE X" when the microsecond timer hits the phase delay
  
  unsigned long start = micros();
  unsigned long now = micros();
  
  while (now - start < 25) { // One 25us cycle
    now = micros();
    int current_time_in_cycle = now - start;
    
    for(int i=0; i<NUM_TEST; i++) {
      if(current_time_in_cycle == test_ring[i].phase_us) {
        // This is where the physical pin would go HIGH
        // digitalWrite(test_ring[i].pin, HIGH); 
        // Serial.print("FIRE: "); Serial.println(i); // Uncomment to see flood of data
      }
    }
  }
  // (In real code, we pull pins LOW after 12us)
}