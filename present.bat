@echo off
rem Serve the slides on localhost (free port) and open them in the default browser.
title P10 slides - close this window to stop
cd /d "%~dp0"
echo Arrow keys: change slide. F: fullscreen. Close this window to stop.
python -c "import webbrowser, http.server as h; s = h.ThreadingHTTPServer(('127.0.0.1', 0), h.SimpleHTTPRequestHandler); webbrowser.open('http://localhost:' + str(s.server_port) + '/tools/slides.html?present#s1'); s.serve_forever()" 2>nul
if errorlevel 1 (
  echo Could not start. Check that Python 3 is installed and in PATH.
  pause
)
