"""Check native format selection without relying on an Instruments recording."""

from pathlib import Path
import subprocess


def test_interval_privacy_formats(tmp_path):
    # Replace only the OS emission macros so we can inspect their arguments.
    include = tmp_path / "os"
    include.mkdir()
    (include / "signpost.h").write_text(r'''
#include <stdint.h>
typedef void *os_log_t;
typedef uint64_t os_signpost_id_t;
static const char *last_name, *last_format, *last_message;
static os_log_t last_log;
static os_signpost_id_t last_id;
static int last_type;
#define capture(type, log, id, name, format, message) do { \
    last_type = type; last_log = log; last_id = id; \
    last_name = name; last_format = format; last_message = message; \
} while (0)
#define os_signpost_interval_begin(log, id, name, format, message) \
    capture(1, log, id, name, format, message)
#define os_signpost_interval_end(log, id, name, format, message) \
    capture(2, log, id, name, format, message)
''')
    source = tmp_path / "check.c"
    source.write_text(r'''
#include <assert.h>
#include <string.h>
#include "signpost_wrap.h"
int main(void) {
    int handle;
    os_log_t log = &handle;
    const char *message = "literal %s and UTF-8: café";
    for (int public_message = 0; public_message <= 1; ++public_message) {
        const char *expected = public_message ? "%{public}s" : "%s";
        signpost_interval_begin(log, 42, message, public_message);
        assert(last_type == 1 && last_log == log && last_id == 42);
        assert(strcmp(last_name, "python") == 0);
        assert(strcmp(last_format, expected) == 0);
        assert(last_message == message);
        signpost_interval_end(log, 42, message, public_message);
        assert(last_type == 2 && last_log == log && last_id == 42);
        assert(strcmp(last_name, "python") == 0);
        assert(strcmp(last_format, expected) == 0);
        assert(last_message == message);
    }
    return 0;
}
''')
    executable = tmp_path / "check"
    wrapper_dir = Path(__file__).resolve().parents[1]
    subprocess.run([
        "xcrun", "clang", "-Wall", "-Wextra", "-Werror",
        "-I", str(tmp_path), "-I", str(wrapper_dir),
        str(source), "-o", str(executable),
    ], check=True)
    subprocess.run([str(executable)], check=True)
