[app]

# Identitas aplikasi
title = FiberHome Unlock Tool
package.name = fiberhomeunlock
package.domain = org.shiegiet

# Sumber kode & aset
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json,txt
source.exclude_dirs = tests,bin,.venv,.github,__pycache__

# Versi & dependensi Python
version = 0.1
requirements = python3,kivy

# Tampilan & orientasi
orientation = portrait
fullscreen = 0

# Izin Android
android.permissions = INTERNET,ACCESS_NETWORK_STATE,ACCESS_WIFI_STATE

# Target SDK, NDK, dan build tools
android.api = 33
android.minapi = 21
android.ndk = 25c
android.ndk_api = 21
android.build_tools_version = 33.0.2
android.accept_sdk_license = True

# Penyimpanan & arsitektur
android.private_storage = True
android.archs = arm64-v8a,armeabi-v7a
android.allow_backup = True
android.enable_androidx = True
android.copy_libs_instead_of_link = False
android.adb_port = 5555

# python-for-android & format output
p4a.branch = master
p4a.bootstrap = sdl2
android.aab = False
android.release_artifact = aab
android.debug_artifact = apk

[buildozer]

# Log & penyimpanan hasil build
log_level = 1
warn_on_root = 1
build_dir = ./.buildozer
bin_dir = ./bin
