"""Opens pong in a real terminal, waits for readings, quits with q, and checks what it leaves behind.

With --offline-start, DNS is broken for the first 5 seconds. This rewrites /etc/resolv.conf, so
only use it in a throwaway container.
"""

import fcntl, os, pty, re, select, struct, subprocess, sys, termios, time

RESOLVER = "/etc/resolv.conf"
offline = "--offline-start" in sys.argv
if offline:
    working = open(RESOLVER).read()
    open(RESOLVER, "w").write("nameserver 127.0.0.1\n")

screen, tty = pty.openpty()
fcntl.ioctl(tty, termios.TIOCSWINSZ, struct.pack("HHHH", 40, 140, 0, 0))
pong = subprocess.Popen([sys.argv[1]], stdin=tty, stdout=tty, stderr=tty, start_new_session=True)
output, first, quit_at = b"", None, None
started = time.monotonic()
while time.monotonic() - started < 20:
    if select.select([screen], [], [], 0.02)[0]:
        output += os.read(screen, 65536)
    elif pong.poll() is not None:
        break
    now = time.monotonic()
    if offline and now - started > 5:
        if first:
            sys.exit("got a reading with DNS broken, so this run proves nothing")
        open(RESOLVER, "w").write(working)
        offline = False
    if first is None and re.search(rb"\d\.\d\dms", output):
        first = now
    if quit_at is None and (now - started > 15 or (first and now - first > 3)):
        os.write(screen, b"q")
        quit_at = now

status = pong.poll()
if status is None:
    pong.kill()
print(f"exit status {status}, first reading {first and round((first - started) * 1000)} ms")
if status != 0 or first is None or b"\x1b[?1049l" not in output:
    sys.exit(f"smoke test failed; last output: {output[-500:]!r}")
