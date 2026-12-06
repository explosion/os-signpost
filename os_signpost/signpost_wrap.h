#pragma once

#include <os/signpost.h>

#define signpost_event_emit(log, event_id, msg, ...) \
  os_signpost_event_emit(log, event_id, "python", "%s", msg)

// Keep both format strings literal: Apple's logging macros require this.
static inline void signpost_interval_begin(os_log_t log,
                                          os_signpost_id_t interval_id,
                                          const char *msg, int public_message) {
  if (public_message) {
    os_signpost_interval_begin(log, interval_id, "python", "%{public}s", msg);
  } else {
    os_signpost_interval_begin(log, interval_id, "python", "%s", msg);
  }
}

static inline void signpost_interval_end(os_log_t log,
                                        os_signpost_id_t interval_id,
                                        const char *msg, int public_message) {
  if (public_message) {
    os_signpost_interval_end(log, interval_id, "python", "%{public}s", msg);
  } else {
    os_signpost_interval_end(log, interval_id, "python", "%s", msg);
  }
}
