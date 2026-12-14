#pragma once
#include <stdint.h>
#include <stdbool.h>

enum { BUTTON_UP = 1, BUTTON_DOWN = 2, BUTTON_OK = 4, BUTTON_BACK = 8 };
enum { BUTTON_UP_REPEAT = 16, BUTTON_DOWN_REPEAT = 32 };
void buttons_init(void);
// Discard prior input and require the encoder switch released for the debounce time.
void buttons_require_release(void);
// One event per call. UP/DOWN per encoder detent (clockwise is DOWN); short OK
// on switch release, BACK once at a 500 ms switch hold.
uint8_t buttons_poll(int64_t now_ms);
// Editor pages: clockwise becomes UP (increase) and fast turns add *_REPEAT steps.
void buttons_set_editing(bool enabled);
