@echo off
setlocal enabledelayedexpansion

:: Path to your config.txt
set "configFile=settings/config.txt"

:: Initialize variable
set "tms_ayala_api_path="

for /f "usebackq tokens=1,* delims==" %%A in ("%configFile%") do (
    if /i "%%A"=="tms_ayala_api_path" (
        set "tms_ayala_api_path=%%B"
    )
)
echo tms_ayala_api_path value is: %tms_ayala_api_path%

cd /d %~dp0

echo ==========================
echo Clearing Laravel Cache...
echo ==========================

:: Go to your Laravel project folder
cd %tms_ayala_api_path%

:: Clear caches
php artisan cache:clear
php artisan config:clear
php artisan route:clear
php artisan view:clear

:: Rebuild caches
php artisan config:cache
php artisan route:cache
php artisan view:cache

:: Optimize
php artisan optimize

echo ==========================
echo Laravel cache cleared and optimized successfully!
echo ==========================