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

# (list) List of inclusions using pattern matching
#source.include_patterns = assets/*,images/*.png

# (list) Source files to exclude (let empty to exclude nothing)
#source.exclude_exts = spec

# (list) List of directory to exclude (let empty to exclude nothing)
source.exclude_dirs = tests, bin, .venv, .github, __pycache__

# (list) List of exclusions using pattern matching
#source.exclude_patterns = license,images/*/*.jpg

# (str) Application versioning (method 1)
version = 0.1

# (str) Application versioning (method 2)
# version.regex = __version__ = ['"](.*)['"]
# version.filename = %(source.dir)s/main.py

# (list) Application requirements
# (str) comma separated e.g requirements = sqlite3,kivy
requirements = python3,kivy

# (str) Custom source folders for requirements
# requirements.source.kivy = ../../kivy

# (list) Garden requirements
#garden_requirements =

# (str) Presplash of the application
#presplash.filename = %(source.dir)s/data/presplash.png

# (str) Icon of the application
#icon.filename = %(source.dir)s/data/icon.png

# (str) Supported orientation (one of landscape, sensorLandscape, portrait or all)
orientation = portrait

# (list) List of service to declare
#services = NAME:ENTRYPOINT_TO_PY,NAME2:ENTRYPOINT_TO_PY2

#
# OSX Specific
#

#
# Android specific
#

# (bool) Indicate if the application should be fullscreen or not
fullscreen = 0

# (string) Presplash background color (for android toolchain)
# ios.kivy_ios_url = https://github.com/kivy/kivy-ios
# ios.kivy_ios_branch = master
# Another platform dependency: hostpython
# requirements.hostpython = python3
# requirements.hostpython_version = 3.11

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

# (str) Android NDK directory (if empty, it will be automatically downloaded.)
#android.ndk_path =

# (str) Android SDK directory (if empty, it will be automatically downloaded.)
#android.sdk_path =

# (str) ANT directory (if empty, it will be automatically downloaded.)
#android.ant_path =

# (bool) If True, then skip trying to update the Android SDK
# android.skip_update = False

# (bool) If True, then automatically accept SDK license
android.accept_sdk_license = True

# (str) Android entry point, default is ok for Kivy-based app
#android.entrypoint = org.kivy.android.PythonActivity

# (str) Full name including package path of the Java class that implements Android Activity
# use that parameter only if you have your own custom class
#android.activity_class_name = org.kivy.android.PythonActivity

# (str) Full name including package path of the Java class that implements Python Service
#android.service_class_name = org.kivy.android.PythonService

# (str) Android additional libraries to copy into libs/armeabi
#android.add_libs_armeabi = libs/android/*.so
#android.add_libs_armeabi_v7a = libs/android-v7a/*.so
#android.add_libs_arm64_v8a = libs/android-arm64-v8a/*.so
#android.add_libs_x86 = libs/android-x86/*.so
#android.add_libs_mips = libs/android-mips/*.so

# (bool) Indicate whether the project should be listed in the application launcher
android.archs = arm64-v8a,armeabi-v7a

# (bool) enables Android auto backup feature (Android API >= 23)
android.allow_backup = True

# (str) XML file for custom backup rules (see android.allow_backup)
# android.backup_rules =

# (str) If you need to supply your own keyspec to sign the APK
# android.keystore =

# (str) Path to a custom android manifest
# android.manifest.xml.path =

# (str) Path to a custom gradle.properties
# android.gradle_properties.path =

# (str) Path to a custom build.gradle
# android.gradle_build_file =

# (list) Java jar files to add to the libs so that they can be included in the slam/apk
# android.add_jars = foo.jar,bar.jar

# (list) Gradle dependencies to add
# android.gradle_dependencies =

# (list) add custom repositories to merge into gradle repository
# android.add_repositories =

# (list) packaging options to add
# android.add_aars =

# (list) Put these files to as-is in the apk/assets directory
# android.add_assets =

# (list) Put these files to as-is in the apk/res directory
# android.add_res =

# (list) copies files to the root of the APK
# android.copy_libs =

# (str) The Android archs to build for, choices: armeabi-v7a, arm64-v8a, x86, x86_64
# (str) Android build-tools version to use
android.build_tools_version = 33.0.2

# (bool) Use AndroidX support libraries (True) or legacy support libraries (False)
android.enable_androidx = True

# (list) The Android app permissions to request at runtime
# android.runtime_permissions =

# (str) python-for-android branch to use, defaults to master
p4a.branch = develop

# (str) p4a local recipes directory
#p4a.local_recipes =

# (str) Git repository to use for p4a
#p4a.url =

# (str) commit to use for p4a
#p4a.fork =

# (list) Android application meta-data to set (key=value format)
# android.meta_data =

# (list) Android library project to add (will be added as a
# project reference to the buildozer.spec)
# android.library_references =

# (str) SSL algorithms to support
# android.p4a_ssl_algorithms =

# (str) Bootstrap to use for android projects
# p4a.bootstrap = sdl2

# (int) port number to specify an explicit port to use for ADB
# android.adb_port = 5555

# (bool) Enable Android app bundle (.aab) instead of .apk
# android.aab = False

# (list) List of Java files to add to the android project (can be str or list)
# android.add_src =

# (list) Android Gradle options to pass to gradle
# android.gradle_options =

# (str) Path to a custom keystore
# android.keystore_path =

# (str) Keystore alias
# android.keystore_alias =

# (str) Keystore password (leave empty to prompt)
# android.keystore_password =

# (str) Key password (leave empty to prompt)
# android.keystore_password_key =

# (bool) Copy library instead of making a link
# android.copy_libs_instead_of_link = False

# (str) The format used to package the APK for release mode (aab or apk)
# android.release_artifact = aab

# (str) The format used to package the APK for debug mode (aab or apk)
# android.debug_artifact = apk

# (list) Pattern to whitelist for copying files into the APK
# android.whitelist =

# (str) Path to a custom AndroidManifest.xml template
# android.manifest_template =

# (str) Path to a custom build.gradle template
# android.gradle_build_file =

# (list) Java jar files to add to the libs so that they can be included in the slam/apk
# android.add_jars = foo.jar,bar.jar

# (list) Gradle dependencies to add
# android.gradle_dependencies =

# (list) add custom repositories to merge into gradle repository
# android.add_repositories =

# (list) packaging options to add
# android.add_aars =

# (list) Put these files to as-is in the apk/assets directory
# android.add_assets =

# (list) Put these files to as-is in the apk/res directory
# android.add_res =

# (list) copies files to the root of the APK
# android.copy_libs =

# (str) The Android archs to build for, choices: armeabi-v7a, arm64-v8a, x86, x86_64
# (str) Android build-tools version to use
android.build_tools_version = 33.0.2

# (bool) Use AndroidX support libraries (True) or legacy support libraries (False)
android.enable_androidx = True

# (list) The Android app permissions to request at runtime
# android.runtime_permissions =

# (str) python-for-android branch to use, defaults to master
p4a.branch = develop

# (str) p4a local recipes directory
#p4a.local_recipes =

# (str) Git repository to use for p4a
#p4a.url =

# (str) commit to use for p4a
#p4a.fork =

# (list) Android application meta-data to set (key=value format)
# android.meta_data =

# (list) Android library project to add (will be added as a
# project reference to the buildozer.spec)
# android.library_references =

# (str) SSL algorithms to support
# android.p4a_ssl_algorithms =

# (str) Bootstrap to use for android projects
# p4a.bootstrap = sdl2

# (int) port number to specify an explicit port to use for ADB
# android.adb_port = 5555

# (bool) Enable Android app bundle (.aab) instead of .apk
# android.aab = False

# (list) List of Java files to add to the android project (can be str or list)
# android.add_src =

# (list) Android Gradle options to pass to gradle
# android.gradle_options =

# (str) Path to a custom keystore
# android.keystore_path =

# (str) Keystore alias
# android.keystore_alias =

# (str) Keystore password (leave empty to prompt)
# android.keystore_password =

# (str) Key password (leave empty to prompt)
# android.keystore_password_key =

# (bool) Copy library instead of making a link
# android.copy_libs_instead_of_link = False

# (str) The format used to package the APK for release mode (aab or apk)
# android.release_artifact = aab

# (str) The format used to package the APK for debug mode (aab or apk)
# android.debug_artifact = apk

# (list) Pattern to whitelist for copying files into the APK
# android.whitelist =

# (str) Path to a custom AndroidManifest.xml template
# android.manifest_template =

# (str) Path to a custom build.gradle template
# android.gradle_build_file =

# (list) Java jar files to add to the libs so that they can be included in the slam/apk
# android.add_jars = foo.jar,bar.jar

# (list) Gradle dependencies to add
# android.gradle_dependencies =

# (list) add custom repositories to merge into gradle repository
# android.add_repositories =

# (list) packaging options to add
# android.add_aars =

# (list) Put these files to as-is in the apk/assets directory
# android.add_assets =

# (list) Put these files to as-is in the apk/res directory
# android.add_res =

# (list) copies files to the root of the APK
# android.copy_libs =

# (str) The Android archs to build for, choices: armeabi-v7a, arm64-v8a, x86, x86_64
# (str) Android build-tools version to use
android.build_tools_version = 33.0.2

# (bool) Use AndroidX support libraries (True) or legacy support libraries (False)
android.enable_androidx = True

# (list) The Android app permissions to request at runtime
# android.runtime_permissions =

# (str) python-for-android branch to use, defaults to master
p4a.branch = develop

# (str) p4a local recipes directory
#p4a.local_recipes =

# (str) Git repository to use for p4a
#p4a.url =

# (str) commit to use for p4a
#p4a.fork =

# (list) Android application meta-data to set (key=value format)
# android.meta_data =

# (list) Android library project to add (will be added as a
# project reference to the buildozer.spec)
# android.library_references =

# (str) SSL algorithms to support
# android.p4a_ssl_algorithms =

# (str) Bootstrap to use for android projects
# p4a.bootstrap = sdl2

# (int) port number to specify an explicit port to use for ADB
# android.adb_port = 5555

# (bool) Enable Android app bundle (.aab) instead of .apk
# android.aab = False

# (list) List of Java files to add to the android project (can be str or list)
# android.add_src =

# (list) Android Gradle options to pass to gradle
# android.gradle_options =

# (str) Path to a custom keystore
# android.keystore_path =

# (str) Keystore alias
# android.keystore_alias =

# (str) Keystore password (leave empty to prompt)
# android.keystore_password =

# (str) Key password (leave empty to prompt)
# android.keystore_password_key =

# (bool) Copy library instead of making a link
# android.copy_libs_instead_of_link = False

# (str) The format used to package the APK for release mode (aab or apk)
# android.release_artifact = aab

# (str) The format used to package the APK for debug mode (aab or apk)
# android.debug_artifact = apk

# (list) Pattern to whitelist for copying files into the APK
# android.whitelist =

# (str) Path to a custom AndroidManifest.xml template
# android.manifest_template =

# (str) Path to a custom build.gradle template
# android.gradle_build_file =

# (list) Java jar files to add to the libs so that they can be included in the slam/apk
# android.add_jars = foo.jar,bar.jar

# (list) Gradle dependencies to add
# android.gradle_dependencies =

# (list) add custom repositories to merge into gradle repository
# android.add_repositories =

# (list) packaging options to add
# android.add_aars =

# (list) Put these files to as-is in the apk/assets directory
# android.add_assets =

# (list) Put these files to as-is in the apk/res directory
# android.add_res =

# (list) copies files to the root of the APK

[buildozer]

# (int) Log level (0 = error only, 1 = info, 2 = debug (with command output))
log_level = 1

# (int) Display warning if run as root (0 = no, 1 = yes)
warn_on_root = 1

# (str) Path to build artifact storage, absolute or relative to spec file
# build_dir = ./.buildozer

# (str) Path to build output (i.e. hin/apk) storage
# bin_dir = ./bin

#    -----------------------------------------------------------------------------
#    List as sections
#
#    section.option = value
#    -----------------------------------------------------------------------------

# Run specific commands (like clean) before building
# pre_build =

# Run specific commands (like clean) after building
# post_build =
