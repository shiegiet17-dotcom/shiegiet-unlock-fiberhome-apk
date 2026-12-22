[app]

title = FiberHome Unlock Tool
package.name = fiberhomeunlock
package.domain = org.shiegiet

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json,txt
source.exclude_dirs = tests,bin,.venv,.github,__pycache__

version = 0.1

requirements = python3,kivy

orientation = portrait

fullscreen = 0

android.permissions = INTERNET,ACCESS_NETWORK_STATE,ACCESS_WIFI_STATE

android.api = 33
android.minapi = 21
android.ndk = 25b
android.ndk_api = 21
android.private_storage = True
android.accept_sdk_license = True

android.archs = arm64-v8a,armeabi-v7a

android.build_tools_version = 33.0.2

android.enable_androidx = True

[buildozer]

log_level = 2
warn_on_root = 1
