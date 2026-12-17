[app]
title = Mika's Games
package.name = mikasgames
package.domain = org.mika
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,ttf,json,wav,ogg,mp3
version = 0.1

requirements = python3,kivy==2.3.0,pyjnius

orientation = portrait
fullscreen = 0

android.api = 33
android.minapi = 21
android.ndk = 25b
android.ndk_api = 21
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True

# Pinned so the build doesn't follow python-for-android's moving master branch
p4a.branch = v2024.01.21

[buildozer]
log_level = 2
warn_on_root = 1
