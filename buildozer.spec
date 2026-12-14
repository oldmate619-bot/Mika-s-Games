[app]

# (str) Title of your application
title = Mika's Games

# (str) Package name (letters and numbers only, no spaces or symbols)
package.name = mikasgames

# (str) Package domain (needed for android/ios packaging)
package.domain = org.mika

# (str) Source code where the main.py live
source.dir = .

# (list) Source files to include (let empty to include all the files)
source.include_exts = py,png,jpg,kv,atlas,html,js,css,json,wav,mp3,ogg

# (list) List of inclusions using pattern matching
source.include_patterns = assets/*

# (str) Application versioning (method 1)
version = 0.1

# (str) Application requirements
# (comma separated e.g. requirements = sqlite3,kivy)
requirements = python3,kivy,pyjnius

# (str) Custom source folders for requirements
# requirements.source.kivy = ../../kivy

# (list) Garden requirements
#garden_requirements =

# (str) Presplash of the application
#presplash.filename = %(source.dir)s/data/presplash.png

# (str) Icon of the application
icon.filename = %(source.dir)s/assets/icon.png

# (str) Supported orientations (one of landscape, sensorLandscape, portrait or all)
orientation = portrait

# (list) List of service to declare
#services = NAME:PATH_TO_FILE

#
# Android specific
#

# (bool) Indicate if the application should be fullscreen or not
fullscreen = 0

# (list) Permissions
android.permissions = android.permission.INTERNET

# (int) Target Android API, should be as high as possible.
#android.api = 35

# (int) Minimum API your APK will support.
#android.minapi = 21

# (int) Android SDK version to use
#android.sdk = 20

# (str) Android NDK version to use
#android.ndk = 25b

# (bool) Use --private data storage (True) or --dir public storage (False)
#android.private_storage = True

# (str) Android entry point, default is ok for Kivy-based app
#android.entrypoint = org.kivy.android.PythonActivity

# (list) Android additional libraries to copy into libs/armeabi
#android.add_libs_armeabi = libs/android/*.so

# (bool) Indicate whether the game should leave screen on
#android.wakelock = False

# (list) Android application meta-data to set (key=value format)
#android.meta_data =

# (list) Android library project to add (will be added in the
# project.properties automatically.)
#android.add_aars =

# (list) Gradle dependencies to add
#android.gradle_dependencies =

# (list) Java classes to add as activities to manifest.
#android.add_activities =

# (str) python-for-android branch to use, defaults to master
#p4a.branch = master

# (str) python-for-android git clone directory (if empty, it will be automatically cloned from github)
#p4a.source_dir =

# (str) The directory in which python-for-android should look for your own build recipes (if empty, it will be automatically checked)
#p4a.local_recipes =

# (str) Filename to the custom Splashscreen for use with --enable-splashscreen
#android.presplash_color = #FFFFFF

# (bool) If True, then skip trying to update the Android sdk
# This can be useful to turn off if you have no internet connection
#android.skip_update = False

# (bool) If True, then automatically accept SDK licenses
# This can be useful to turn off if you have no internet connection
#android.accept_sdk_license = False

# (str) Android logcat filters to use
#android.logcat_filters = *:S python:D

# (bool) Copy library instead of making a libpymodules.so
#android.copy_libs = 1

# (str) The Android arch to build for, choices: armeabi-v7a, arm64-v8a, x86, x86_64
#android.arch = arm64-v8a

# (int) overrides automatic versionCode computation (used in fairness with google play)
# this is important to increase even if version above isn't bumped
#android.numeric_version = 1

# (bool) enables Android auto backup feature (Android API >=23)
#android.allow_backup = True

# (str) XML file for custom backup rules (see android.allow_backup)
#android.backup_rules =

# (str) if you need to force a particular android manifest template
#android.manifest.custom_src =

# (str) XML file to include as an intent filters in <activity> tag
#android.manifest.intent_filters =

# (str) launchMode to set for the main activity
#android.manifest.launch_mode = standard

# (str) screenOrientation to set for the main activity.
# Overrides orientation setting if set.
#android.manifest.orientation = fullSensor

# (bool) Indicate if the application should be compiled with ABI splits
#android.enable_androidx = True

[buildozer]

# (int) Log level (0 = error only, 1 = info, 2 = debug (with command output))
log_level = 2

# (int) Display warning if run as root (0 = no, 1 = yes)
warn_on_root = 1

# (str) Path to build artifact storage, absolute or relative to spec file
# build_dir = ./.buildozer

# (str) Path to build output (i.e. bin/.whl or bin/.apk)
# bin_dir = ./bin
