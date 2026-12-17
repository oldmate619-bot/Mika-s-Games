Change or add these lines in buildozer.spec (keep your title, package.name,
source.dir, version, etc. as they are):

[app]
# Pin Kivy so it matches the pinned toolchain
requirements = python3,kivy==2.3.0,pyjnius

android.api = 33
android.minapi = 21
android.ndk = 25b
android.ndk_api = 21
android.archs = arm64-v8a, armeabi-v7a

# Lets you drop "yes |" from the workflow (that's what caused "yes: Broken pipe")
android.accept_sdk_license = True

# THE FIX: stop following python-for-android's moving "master" branch
p4a.branch = v2024.01.21

[buildozer]
log_level = 2
warn_on_root = 1
