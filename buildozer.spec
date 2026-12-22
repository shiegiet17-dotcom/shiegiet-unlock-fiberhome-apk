[app]

# (str) Title of your application
title = FiberHome Unlock Tool

# (str) Package name
package.name = fiberhomeunlock

# (str) Package domain (needed for android/ios packaging)
package.domain = org.shiegiet

# (str) Source code where the main.py live
source.dir = .

# (list) Source files to include (let empty to include all the files)
source.include_exts = py,png,jpg,kv,atlas,json,txt

# (list) Source files to exclude (let empty to exclude nothing)
#source.exclude_exts = spec

# (list) List of directory to exclude (let empty to exclude nothing)
source.exclude_dirs = tests, bin, .venv, .github, __pycache__

# (str) Application versioning (method 1)
version = 0.1

# (list) Application requirements
requirements = python3,kivy

# (str) Supported orientation (one of landscape, sensorLandscape, portrait or all)
orientation = portrait

# (bool) Indicate if the application should be fullscreen or not
fullscreen = 0

# (list) Permissions
android.permissions = INTERNET,ACCESS_NETWORK_STATE,ACCESS_WIFI_STATE

# (int) Target Android API, should be as high as possible.
android.api = 33

# (int) Minimum API your APK will support.
android.minapi = 21

# (str) Android NDK version to use
android.ndk = 28c

# (int) Android NDK API to use. This is the minimum API your SDK will support.
android.ndk_api = 21

# (bool) Use --private data storage (True) or --dir public storage (False)
android.private_storage = True

# (bool) If True, then automatically accept SDK license
android.accept_sdk_license = True

# (str) The Android archs to build for, choices: armeabi-v7a, arm64-v8a, x86, x86_64
android.archs = arm64-v8a,armeabi-v7a

# (bool) enables Android auto backup feature (Android API >= 23)
android.allow_backup = True

# (str) Android build-tools version to use
android.build_tools_version = 33.0.2

# (bool) Use AndroidX support libraries (True) or legacy support libraries (False)
android.enable_androidx = True

# (str) python-for-android branch to use, defaults to master
p4a.branch = develop

# (str) Bootstrap to use for android projects
p4a.bootstrap = sdl2

# (int) port number to specify an explicit port to use for ADB
android.adb_port = 5555

# (bool) Enable Android app bundle (.aab) instead of .apk
android.aab = False

# (bool) Copy library instead of making a link
android.copy_libs_instead_of_link = False

# (str) The format used to package the APK for release mode (aab or apk)
android.release_artifact = aab

# (str) The format used to package the APK for debug mode (aab or apk)
android.debug_artifact = apk

[buildozer]

# (int) Log level (0 = error only, 1 = info, 2 = debug (with command output))
log_level = 1

# (int) Display warning if run as root (0 = no, 1 = yes)
warn_on_root = 1

# Run specific commands (like clean) before building
# pre_build =

# Run specific commands (like clean) after building
# post_build =
