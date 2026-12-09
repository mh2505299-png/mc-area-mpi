# Failure log

## 1. no configuration file provided: not found
Command: docker compose up -d
Cause: PowerShell was open in C:\WINDOWS\system32, not in lab\config.
Fix: cd into the lab\config folder, then rerun.

## 2. Docker API connection failure
Message: failed to connect to the docker API at npipe:////./pipe/dockerDesktopLinuxEngine ... The system cannot find the file specified.
Cause: Docker Desktop was not running.
Fix: start Docker Desktop, wait for "Engine running", rerun.

## 3. Folder opened inside the zip
Path looked like ...\SCx61_Week02_Student_Lab_v2.zip\lab\config
Cause: zip was not extracted.
Fix: Extract All, then cd into the extracted folder.
