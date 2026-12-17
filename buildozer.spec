[app]

# Title of your application
title = Mikas Games

# Package name
package.name = mikasgames

# Package domain (needed for android/ios packaging)
package.domain = org.mikasgames

# Source code where the main.py live
source.dir = .

# Source files to include (let empty to include all the files)
source.include_exts = py,png,jpg,kv,atlas,html,css,js,svg,json

# Application versioning
version = 1.0.0

# Application requirements
requirements = python3,kivy==2.3.0,pyjnius,android

# Supported orientation (one of landscape, sensorLandscape, portrait, sensorPortrait or all)
orientation = portrait

# Fullscreen mode (1 = fullscreen, 0 = show status bar)
fullscreen = 1

# Android specific
android.permissions = 
android.api = 33
android.minapi = 24
android.ndk = 25b
android.accept_sdk_license = True

# Pinned so the build doesn't follow python-for-android's moving master branch
p4a.branch = v2024.01.21
android.archs = arm64-v8a, armeabi-v7a
android.allow_backup = True

# Icon
icon.filename = %(source.dir)s/assets/icon.png

[buildozer]
log_level = 2
warn_on_root = 1
