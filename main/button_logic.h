#pragma once
#include <stdbool.h>
#include "buttons.h"

// Quadrature decoder. ab = (CLK level << 1) | DT level; both idle HIGH (3).
typedef struct { uint8_t ab; int8_t quarters; } encoder_t;
// Returns +1 for a clockwise detent, -1 for anticlockwise, otherwise 0.
// No timing or I/O, so it is safe to call from the GPIO interrupt handler.
int encoder_decode(encoder_t *encoder, uint8_t ab);

typedef struct {
    bool raw, stable, armed, ok_active, long_sent, editing;
    int64_t changed, released_since, ok_since, last_step;
    int pending, boost, last_direction; // Queued steps; positive is clockwise.
} button_logic_t;

void button_logic_reset(button_logic_t *state, bool pressed);
// pressed: switch level now. detents: clockwise-positive detents since the last call.
uint8_t button_logic_update(button_logic_t *state, bool pressed, int detents, int64_t now_ms);
