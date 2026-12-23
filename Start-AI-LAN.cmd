@echo off
echo Only share the invite with trusted players on your private network.
echo Each player can generate maps billed to your OpenAI API account.
choice /M "Start shared golf server"
if errorlevel 2 exit /b
call "%~dp0Start-AI.cmd" --lan
